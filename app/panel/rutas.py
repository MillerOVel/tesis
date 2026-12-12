"""Rutas del panel sin código. Los formularios funcionan sin JavaScript (redirección después
de guardar); con HTMX, guardan sin recargar y muestran un aviso."""

import json
import logging
import os
from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime
from pathlib import Path

from fastapi import APIRouter, Depends, File, Form, HTTPException, Request, UploadFile
from fastapi.responses import HTMLResponse, RedirectResponse, Response
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.avisos.derivacion import leer_whatsapp
from app.avisos.servicio import CANALES as NOMBRES_CANAL
from app.avisos.servicio import ServicioAvisos
from app.catalogo.servicio import (
    PATRON_PENDIENTE,
    TIPOS_POLITICA,
    DatosProducto,
    DatosVariante,
    ErrorValidacion,
    ServicioCatalogo,
    leer_atributos,
    leer_precio,
    leer_stock,
)
from app.cuentas import servicio as cuentas
from app.datos.modelos import Aviso, Conversacion, Mensaje, Negocio, Producto
from app.interfaz import crear_plantillas
from app.panel import resumen
from app.recuperacion.indexador import ETIQUETAS_POLITICA
from app.vision.imagenes import tipo_imagen

log = logging.getLogger(__name__)

plantillas = crear_plantillas(Path(__file__).parent / "plantillas")
router = APIRouter(prefix="/panel")

COOKIE_SESION = "vende_sesion"

# Avisos tras guardar (?guardado=…): los muestra la plantilla base como notificación.
AVISOS = {
    "producto": "Producto guardado",
    "eliminado": "Producto eliminado",
    "fotos": "Fotos subidas",
    "foto-eliminada": "Foto eliminada",
    "stock": "Stock actualizado. Tu asistente ya responde con estas cantidades.",
    "nombre": "Nombre actualizado",
    "tono": "Tono guardado. Tu asistente ya habla así.",
    "politicas": "Políticas guardadas. Tu asistente ya las usa.",
    "whatsapp": "WhatsApp guardado. Tu asistente lo dará a quien quiera comprar.",
    "atendido": "Aviso marcado como atendido",
    "telegram-quitado": "Telegram desconectado. Los avisos quedan solo en el panel.",
    "fotos-analizadas": "Fotos analizadas. Completa el precio y las unidades de cada producto.",
    "descartada": "Foto descartada",
    "lote": "Productos guardados. Tu asistente ya los ofrece.",
}
# Fotos por lote y análisis simultáneos (cada foto es una llamada al modelo).
MAX_FOTOS_LOTE = 20
ANALISIS_SIMULTANEOS = 3
plantillas.env.globals["avisos"] = AVISOS
plantillas.env.filters["whatsapp_legible"] = lambda n: (
    f"{n[2:5]} {n[5:8]} {n[8:]}" if n and len(n) == 11 and n.startswith("519") else n or ""
)
plantillas.env.filters["en_lima"] = lambda f: resumen.en_lima(f).strftime("%d/%m %H:%M")


def obtener_sesion(request: Request) -> Iterator[Session]:
    with request.app.state.sesiones() as sesion:
        yield sesion


def servicio(request: Request) -> ServicioCatalogo:
    return request.app.state.catalogo


async def obtener_negocio(
    slug: str, request: Request, sesion: Session = Depends(obtener_sesion)
) -> Negocio:
    """Negocio del dueño con sesión abierta. En los POST exige además el token CSRF."""
    abierta = cuentas.sesion_vigente(sesion, request.cookies.get(COOKIE_SESION))
    if abierta is None:
        raise HTTPException(303, headers={"Location": "/panel/ingresar"})
    negocio = abierta.usuario.negocio
    if negocio.slug != slug:
        # Igual que un negocio inexistente: no revela qué otros negocios hay.
        raise HTTPException(404, "Negocio no encontrado")
    if request.method == "POST":
        enviado = request.headers.get("x-csrf-token") or (await request.form()).get("csrf")
        if not cuentas.csrf_valido(abierta, enviado):
            raise HTTPException(403, "El formulario venció. Recarga la página y reintenta.")
    request.state.csrf = abierta.csrf
    request.state.slug = negocio.slug
    request.state.negocio_nombre = negocio.nombre
    request.state.avisos_pendientes = sesion.scalar(
        select(func.count())
        .select_from(Aviso)
        .where(Aviso.negocio_id == negocio.id, Aviso.estado == "pendiente")
    )
    return negocio


def ir(url: str) -> RedirectResponse:
    return RedirectResponse(url, status_code=303)


def _con_sesion(url: str, token: str) -> RedirectResponse:
    respuesta = ir(url)
    respuesta.set_cookie(
        COOKIE_SESION,
        token,
        max_age=int(cuentas.DURACION_SESION.total_seconds()),
        path="/panel",
        httponly=True,
        samesite="lax",
        # En producción (HTTPS) poner VENDE_COOKIE_SEGURA=1; en local se usa http.
        secure=os.environ.get("VENDE_COOKIE_SEGURA") == "1",
    )
    return respuesta


# Cuenta: ingreso, registro y salida -------------------------------------------------------
@router.get("")
def inicio(request: Request, sesion: Session = Depends(obtener_sesion)):
    abierta = cuentas.sesion_vigente(sesion, request.cookies.get(COOKIE_SESION))
    return ir(f"/panel/{abierta.usuario.negocio.slug}" if abierta else "/panel/ingresar")


@router.get("/ingresar", response_class=HTMLResponse)
def form_ingresar(request: Request):
    return plantillas.TemplateResponse(request, "ingresar.html", {})


@router.post("/ingresar")
def ingresar(
    request: Request,
    usuario: str = Form(""),
    clave: str = Form(""),
    sesion: Session = Depends(obtener_sesion),
):
    cuenta = cuentas.autenticar(sesion, usuario, clave)
    if cuenta is None:
        return plantillas.TemplateResponse(
            request,
            "ingresar.html",
            {"usuario": usuario, "error": "Usuario o contraseña incorrectos."},
            status_code=401,
        )
    token = cuentas.abrir_sesion(sesion, cuenta)
    sesion.commit()
    return _con_sesion(f"/panel/{cuenta.negocio.slug}", token)


@router.get("/registro", response_class=HTMLResponse)
def form_registro(request: Request):
    return plantillas.TemplateResponse(request, "registro.html", {})


@router.post("/registro")
def registrar(
    request: Request,
    nombre: str = Form(""),
    usuario: str = Form(""),
    clave: str = Form(""),
    confirmacion: str = Form(""),
    sesion: Session = Depends(obtener_sesion),
    catalogo: ServicioCatalogo = Depends(servicio),
):
    try:
        cuenta = cuentas.registrar(sesion, catalogo, nombre, usuario, clave, confirmacion)
    except ErrorValidacion as exc:
        sesion.rollback()
        return plantillas.TemplateResponse(
            request,
            "registro.html",
            {"nombre": nombre, "usuario": usuario, "error": str(exc)},
            status_code=422,
        )
    token = cuentas.abrir_sesion(sesion, cuenta)
    sesion.commit()
    return _con_sesion(f"/panel/{cuenta.negocio.slug}", token)


@router.post("/salir")
def salir(request: Request, sesion: Session = Depends(obtener_sesion)):
    cuentas.cerrar_sesion(sesion, request.cookies.get(COOKIE_SESION))
    sesion.commit()
    respuesta = ir("/panel/ingresar")
    respuesta.delete_cookie(COOKIE_SESION, path="/panel")
    return respuesta


# Guardado: con HTMX responde un aviso sin recargar; sin JavaScript, redirige ---------------
def guardado(request: Request, url: str, aviso: str, *eventos: str) -> Response:
    if request.headers.get("hx-request"):
        disparadores = {"aviso": {"texto": aviso, "tipo": "ok"}, **dict.fromkeys(eventos, True)}
        return Response(
            headers={"HX-Trigger": json.dumps(disparadores), "HX-Reswap": "none"},
        )
    return ir(url)


def error_htmx(mensaje: str) -> Response:
    # 200 con HX-Reswap none: HTMX muestra el aviso y deja el formulario como está.
    aviso = json.dumps({"aviso": {"texto": mensaje, "tipo": "error"}})
    return Response(headers={"HX-Trigger": aviso, "HX-Reswap": "none"})


# Inicio -----------------------------------------------------------------------------------
@router.get("/{slug}", response_class=HTMLResponse)
def inicio_negocio(
    request: Request,
    negocio: Negocio = Depends(obtener_negocio),
    sesion: Session = Depends(obtener_sesion),
):
    datos = resumen.calcular(sesion, negocio)
    maximo = max((n for _, n in datos.por_dia), default=0)
    return plantillas.TemplateResponse(
        request,
        "inicio.html",
        {"negocio": negocio, "resumen": datos, "maximo": maximo,
         "pasos": pasos_configuracion(negocio)},
    )  # fmt: skip


def pasos_configuracion(negocio: Negocio) -> list[dict]:
    """Lista de lo que falta para que el asistente responda bien (ayuda para el dueño)."""
    politicas = {p.tipo for p in negocio.politicas}
    sin_foto = sum(not p.imagenes for p in negocio.productos)
    base = f"/panel/{negocio.slug}"
    return [
        {"listo": bool(negocio.productos), "texto": "Agrega tus productos",
         "url": f"{base}/productos/desde-foto"},
        {"listo": bool(negocio.productos) and sin_foto == 0,
         "texto": "Sube una foto de cada producto"
         + (f" (faltan {sin_foto})" if negocio.productos and sin_foto else ""),
         "url": f"{base}/productos"},
        {"listo": "envio" in politicas, "texto": "Escribe cómo haces los envíos",
         "url": f"{base}/negocio#pol-envio"},
        {"listo": "horario" in politicas, "texto": "Indica tu horario de atención",
         "url": f"{base}/negocio#pol-horario"},
        {"listo": bool(negocio.tono), "texto": "Elige cómo habla tu asistente",
         "url": f"{base}/negocio#tono"},
        {"listo": bool(negocio.whatsapp), "texto": "Registra tu WhatsApp para cerrar ventas",
         "url": f"{base}/avisos#whatsapp"},
    ]  # fmt: skip


# Catálogo ---------------------------------------------------------------------------------
@router.get("/{slug}/productos", response_class=HTMLResponse)
def ver_productos(
    request: Request,
    negocio: Negocio = Depends(obtener_negocio),
    catalogo: ServicioCatalogo = Depends(servicio),
):
    categorias = sorted({p.categoria.strip().lower() for p in negocio.productos if p.categoria})
    return plantillas.TemplateResponse(
        request,
        "productos.html",
        {
            "negocio": negocio,
            "categorias": categorias,
            "fotos_pendientes": len(catalogo.propuestas(negocio)),
        },
    )


# Stock rápido -----------------------------------------------------------------------------
def _form_stock(request, negocio, error=None, enviado=None, status_code=200):
    return plantillas.TemplateResponse(
        request,
        "stock.html",
        {"negocio": negocio, "error": error, "enviado": enviado or {}},
        status_code=status_code,
    )


@router.get("/{slug}/stock", response_class=HTMLResponse)
def ver_stock(request: Request, negocio: Negocio = Depends(obtener_negocio)):
    return _form_stock(request, negocio)


@router.post("/{slug}/stock")
async def guardar_stock(
    request: Request,
    negocio: Negocio = Depends(obtener_negocio),
    sesion: Session = Depends(obtener_sesion),
):
    """Actualiza el stock de todas las variantes en un solo envío. El stock se lee vigente al
    responder, así que no hace falta reindexar."""
    formulario = await request.form()
    enviado = {k: str(v) for k, v in formulario.items() if k.startswith("stock-")}
    nuevos, errores = {}, []
    for producto in negocio.productos:
        for variante in producto.variantes:
            texto = enviado.get(f"stock-{variante.id}")
            if texto is None:
                continue
            try:
                nuevos[variante] = leer_stock(texto)
            except ErrorValidacion as exc:
                detalle = " · ".join(x for x in (variante.talla, variante.color) if x)
                errores.append(f"{producto.nombre} ({detalle}): {exc}")
    if errores:
        if request.headers.get("hx-request"):
            return error_htmx(" ".join(errores))
        return _form_stock(request, negocio, " ".join(errores), enviado, 422)
    for variante, stock in nuevos.items():
        variante.stock = stock
    sesion.commit()
    return guardado(
        request, f"/panel/{negocio.slug}/stock?guardado=stock", AVISOS["stock"], "stock-guardado"
    )


# Mi negocio: nombre, tono y políticas -----------------------------------------------------
EJEMPLOS_POLITICA = {
    "envio": "Ejemplo: Delivery en Lima en 24 a 48 horas, S/ 10. Provincias por Shalom, "
    "pago al recoger.",
    "horario": "Ejemplo: Lunes a sábado de 9:00 a 19:00.",
    "pago": "Ejemplo: Yape, Plin y transferencia BCP.",
    "cambios": "Ejemplo: Cambios de talla dentro de los 7 días, con etiqueta.",
    "otro": "Cualquier otra cosa que tus clientes suelan preguntar.",
}
ICONOS_POLITICA = {
    "envio": "camion", "horario": "reloj", "pago": "billete", "cambios": "capas",
    "otro": "mensaje",
}  # fmt: skip


@router.get("/{slug}/negocio", response_class=HTMLResponse)
def ver_negocio(request: Request, negocio: Negocio = Depends(obtener_negocio)):
    return plantillas.TemplateResponse(
        request,
        "negocio.html",
        {
            "negocio": negocio,
            "politicas": {p.tipo: p.texto for p in negocio.politicas},
            "etiquetas": ETIQUETAS_POLITICA,
            "ejemplos": EJEMPLOS_POLITICA,
            "iconos": ICONOS_POLITICA,
        },
    )


@router.post("/{slug}/nombre")
def guardar_nombre(
    request: Request,
    nombre: str = Form(""),
    negocio: Negocio = Depends(obtener_negocio),
    sesion: Session = Depends(obtener_sesion),
):
    try:
        ServicioCatalogo.actualizar_nombre(negocio, nombre)
    except ErrorValidacion as exc:
        if request.headers.get("hx-request"):
            return error_htmx(str(exc))
        return ir(f"/panel/{negocio.slug}/negocio?error=nombre")
    sesion.commit()
    return guardado(request, f"/panel/{negocio.slug}/negocio?guardado=nombre", AVISOS["nombre"])


@router.post("/{slug}/tono")
def guardar_tono(
    request: Request,
    tono: str = Form(""),
    negocio: Negocio = Depends(obtener_negocio),
    sesion: Session = Depends(obtener_sesion),
):
    ServicioCatalogo.actualizar_tono(negocio, tono)
    sesion.commit()
    return guardado(request, f"/panel/{negocio.slug}/negocio?guardado=tono", AVISOS["tono"])


@router.post("/{slug}/politicas")
async def guardar_politicas(
    request: Request,
    negocio: Negocio = Depends(obtener_negocio),
    sesion: Session = Depends(obtener_sesion),
    catalogo: ServicioCatalogo = Depends(servicio),
):
    formulario = await request.form()
    for tipo in TIPOS_POLITICA:
        catalogo.guardar_politica(sesion, negocio, tipo, str(formulario.get(tipo, "")))
    sesion.commit()
    return guardado(
        request, f"/panel/{negocio.slug}/negocio?guardado=politicas", AVISOS["politicas"]
    )


# Probar el asistente ----------------------------------------------------------------------
@router.get("/{slug}/probar", response_class=HTMLResponse)
def probar(request: Request, negocio: Negocio = Depends(obtener_negocio)):
    return plantillas.TemplateResponse(
        request,
        "probar.html",
        {
            "negocio": negocio,
            "url_chat": str(request.base_url).rstrip("/") + f"/chat/{negocio.slug}",
            "url_catalogo": str(request.base_url).rstrip("/") + f"/catalogo/{negocio.slug}",
        },
    )


# Avisos: ventas y consultas derivadas al dueño ---------------------------------------------
def avisos_servicio(request: Request) -> ServicioAvisos:
    return request.app.state.avisos


def _pagina_avisos(
    request, negocio, sesion, avisos, enlace_telegram=None, error=None, status_code=200
):
    filas = sesion.scalars(
        select(Aviso)
        .where(Aviso.negocio_id == negocio.id)
        .order_by((Aviso.estado == "pendiente").desc(), Aviso.actualizado_en.desc())
        .limit(50)
    ).all()
    ids = {i for a in filas for i in (a.productos or [])}
    nombres = dict(
        sesion.execute(
            select(Producto.id, Producto.nombre).where(
                Producto.negocio_id == negocio.id, Producto.id.in_(ids)
            )
        ).all()
    )
    return plantillas.TemplateResponse(
        request,
        "avisos.html",
        {
            "negocio": negocio,
            "lista_avisos": filas,
            "nombres_productos": nombres,
            "canales": NOMBRES_CANAL,
            "canal_disponible": avisos.canal_disponible,
            "enlace_telegram": enlace_telegram,
            "error": error,
        },
        status_code=status_code,
    )


@router.get("/{slug}/avisos", response_class=HTMLResponse)
def ver_avisos(
    request: Request,
    negocio: Negocio = Depends(obtener_negocio),
    sesion: Session = Depends(obtener_sesion),
    avisos: ServicioAvisos = Depends(avisos_servicio),
):
    return _pagina_avisos(request, negocio, sesion, avisos)


@router.post("/{slug}/whatsapp")
def guardar_whatsapp(
    request: Request,
    whatsapp: str = Form("", max_length=30),
    negocio: Negocio = Depends(obtener_negocio),
    sesion: Session = Depends(obtener_sesion),
    avisos: ServicioAvisos = Depends(avisos_servicio),
):
    try:
        negocio.whatsapp = leer_whatsapp(whatsapp)
    except ValueError as exc:
        if request.headers.get("hx-request"):
            return error_htmx(str(exc))
        sesion.rollback()
        return _pagina_avisos(request, negocio, sesion, avisos, error=str(exc), status_code=422)
    sesion.commit()
    return guardado(request, f"/panel/{negocio.slug}/avisos?guardado=whatsapp", AVISOS["whatsapp"])


@router.post("/{slug}/avisos/telegram", response_class=HTMLResponse)
def conectar_telegram(
    request: Request,
    negocio: Negocio = Depends(obtener_negocio),
    sesion: Session = Depends(obtener_sesion),
    avisos: ServicioAvisos = Depends(avisos_servicio),
):
    """Genera el enlace de un solo uso que registra el Telegram del dueño (vence en 30 min).
    Se muestra en la respuesta, sin redirección, para que el código no quede en la URL."""
    enlace = avisos.generar_vinculo(negocio)
    if enlace is None:
        error = "El canal de Telegram no está disponible ahora. Intenta más tarde."
        return _pagina_avisos(request, negocio, sesion, avisos, error=error, status_code=503)
    sesion.commit()
    return _pagina_avisos(request, negocio, sesion, avisos, enlace_telegram=enlace)


@router.post("/{slug}/avisos/telegram/quitar")
def quitar_telegram(
    negocio: Negocio = Depends(obtener_negocio),
    sesion: Session = Depends(obtener_sesion),
):
    ServicioAvisos.desvincular(negocio)
    sesion.commit()
    return ir(f"/panel/{negocio.slug}/avisos?guardado=telegram-quitado")


@router.post("/{slug}/avisos/{aviso_id}/atendido")
def marcar_atendido(
    aviso_id: int,
    venta: str = Form(""),
    negocio: Negocio = Depends(obtener_negocio),
    sesion: Session = Depends(obtener_sesion),
):
    """Marca el aviso como atendido; en una compra, el dueño indica si la venta se concretó."""
    aviso = sesion.get(Aviso, aviso_id)
    if aviso is None or aviso.negocio_id != negocio.id:
        raise HTTPException(404, "Aviso no encontrado")
    aviso.estado = "atendido"
    aviso.atendido_en = datetime.now(UTC)
    aviso.resultado_venta = {"si": "vendida", "no": "no_vendida"}.get(venta)
    sesion.commit()
    return ir(f"/panel/{negocio.slug}/avisos?guardado=atendido")


@router.get("/{slug}/conversaciones/{conversacion_id}", response_class=HTMLResponse)
def ver_conversacion(
    request: Request,
    conversacion_id: str,
    negocio: Negocio = Depends(obtener_negocio),
    sesion: Session = Depends(obtener_sesion),
):
    conversacion = sesion.get(Conversacion, conversacion_id)
    if conversacion is None or conversacion.negocio_id != negocio.id:
        raise HTTPException(404, "Conversación no encontrada")
    mensajes = sesion.scalars(
        select(Mensaje).where(Mensaje.conversacion_id == conversacion.id).order_by(Mensaje.id)
    ).all()
    avisos = sesion.scalars(
        select(Aviso).where(Aviso.conversacion_id == conversacion.id).order_by(Aviso.id)
    ).all()
    # Productos cuyas fotos envió el asistente (pueden haberse borrado después).
    ids = {i for m in mensajes for i in (m.productos_mostrados or [])}
    productos = {
        p.id: p
        for p in sesion.scalars(
            select(Producto).where(Producto.negocio_id == negocio.id, Producto.id.in_(ids))
        )
    }
    return plantillas.TemplateResponse(
        request,
        "conversacion.html",
        {
            "negocio": negocio,
            "conversacion": conversacion,
            "mensajes": mensajes,
            "lista_avisos": avisos,
            "productos": productos,
            "canales": NOMBRES_CANAL,
        },
    )


# Productos --------------------------------------------------------------------------------
def _form_producto(
    request, negocio, producto=None, datos=None, error=None, status_code=200, url_pendiente=None
):
    return plantillas.TemplateResponse(
        request,
        "producto.html",
        {
            "negocio": negocio,
            "producto": producto,
            "datos": datos,
            "error": error,
            "url_pendiente": url_pendiente,
        },
        status_code=status_code,
    )


def _datos_producto(
    nombre, precio, descripcion, categoria, atributos, talla, color, stock, precio_variante
) -> DatosProducto:
    filas = zip(talla, color, stock, precio_variante, strict=True)
    return DatosProducto(
        nombre=nombre,
        precio=leer_precio(precio),
        descripcion=descripcion,
        categoria=categoria,
        atributos=leer_atributos(atributos),
        variantes=[
            DatosVariante(
                t, c, leer_stock(s), leer_precio(p, "precio de la variante", opcional=True)
            )
            for t, c, s, p in filas
        ],
    )


# Producto desde una foto (la IA propone, el dueño corrige) -----------------------------
# Declaradas antes de /productos/{producto_id} para que "desde-foto" no se lea como un id.
@router.get("/{slug}/productos/desde-foto", response_class=HTMLResponse)
def form_desde_foto(request: Request, negocio: Negocio = Depends(obtener_negocio)):
    return plantillas.TemplateResponse(request, "desde_foto.html", {"negocio": negocio})


@router.post("/{slug}/productos/desde-foto", response_class=HTMLResponse)
def proponer_desde_foto(
    request: Request,
    archivo: UploadFile = File(...),
    negocio: Negocio = Depends(obtener_negocio),
    catalogo: ServicioCatalogo = Depends(servicio),
):
    return _proponer_una(request, negocio, catalogo, archivo.file.read())


def _proponer_una(request, negocio, catalogo, contenido: bytes):
    try:
        nombre_foto = catalogo.guardar_pendiente(negocio, contenido)
        tipo_mime = tipo_imagen(contenido)[0]
        propuesta = request.app.state.analizador.proponer_producto(contenido, tipo_mime)
    except ErrorValidacion as exc:
        return plantillas.TemplateResponse(
            request, "desde_foto.html", {"negocio": negocio, "error": str(exc)}, status_code=422
        )
    except Exception:
        log.exception("Falla al analizar la foto del producto")
        return plantillas.TemplateResponse(
            request,
            "desde_foto.html",
            {
                "negocio": negocio,
                "error": "No se pudo analizar la foto. Inténtalo de nuevo o registra el "
                "producto manualmente.",
            },
            status_code=502,
        )
    filas = [(propuesta.talla or "", c, "", "") for c in propuesta.colores] or [
        (propuesta.talla or "", "", "", "")
    ]
    datos = {
        "nombre": propuesta.nombre,
        "precio": "",
        "descripcion": propuesta.descripcion,
        "categoria": propuesta.categoria,
        "atributos": "\n".join(f"{k}: {v}" for k, v in propuesta.atributos.items()),
        "variantes": filas,
        "imagen_pendiente": nombre_foto,
    }
    return _form_producto(
        request, negocio, None, datos, url_pendiente=catalogo.url_pendiente(negocio, nombre_foto)
    )


# Varios productos a la vez: una foto por producto -----------------------------------------
def _analizar(analizador, contenido: bytes) -> dict:
    """Propuesta de la IA para una foto; si el análisis falla, campos vacíos con el aviso."""
    try:
        p = analizador.proponer_producto(contenido, tipo_imagen(contenido)[0])
    except Exception:
        log.exception("Falla al analizar una foto del lote")
        return {
            "nombre": "", "categoria": "", "descripcion": "", "colores": [], "talla": "",
            "atributos": {}, "error": "No se pudo analizar esta foto; complétala a mano.",
        }  # fmt: skip
    return {
        "nombre": p.nombre, "categoria": p.categoria, "descripcion": p.descripcion,
        "colores": p.colores, "talla": p.talla or "", "atributos": p.atributos,
    }  # fmt: skip


@router.post("/{slug}/productos/desde-fotos", response_class=HTMLResponse)
def proponer_desde_fotos(
    request: Request,
    archivos: list[UploadFile] = File(...),
    negocio: Negocio = Depends(obtener_negocio),
    catalogo: ServicioCatalogo = Depends(servicio),
):
    """Analiza varias fotos (una por producto) y deja las propuestas para revisarlas juntas.
    Con una sola foto sigue el flujo de un producto."""
    contenidos = [a.file.read() for a in archivos if a.filename]
    if len(contenidos) == 1:
        return _proponer_una(request, negocio, catalogo, contenidos[0])
    error = None
    if not contenidos:
        error = "Elige al menos una foto."
    elif len(contenidos) > MAX_FOTOS_LOTE:
        error = f"Puedes subir hasta {MAX_FOTOS_LOTE} fotos a la vez."
    if error:
        return plantillas.TemplateResponse(
            request, "desde_foto.html", {"negocio": negocio, "error": error}, status_code=422
        )
    validas, rechazadas = [], 0
    for contenido in contenidos:
        try:
            validas.append((catalogo.guardar_pendiente(negocio, contenido), contenido))
        except ErrorValidacion:
            rechazadas += 1
    analizador = request.app.state.analizador
    with ThreadPoolExecutor(ANALISIS_SIMULTANEOS) as hilos:
        propuestas = list(hilos.map(lambda v: _analizar(analizador, v[1]), validas))
    for (nombre, _), propuesta in zip(validas, propuestas, strict=True):
        catalogo.guardar_propuesta(negocio, nombre, propuesta)
    url = f"/panel/{negocio.slug}/productos/revisar?guardado=fotos-analizadas"
    return ir(url + (f"&rechazadas={rechazadas}" if rechazadas else ""))


def _pagina_revisar(
    request, negocio, catalogo, enviado=None, errores=None, status_code=200, guardados=0
):
    return plantillas.TemplateResponse(
        request,
        "revisar.html",
        {
            "negocio": negocio,
            "propuestas": catalogo.propuestas(negocio),
            "enviado": enviado or {},
            "errores": errores or {},
            "rechazadas": request.query_params.get("rechazadas"),
            "guardados": guardados,
        },
        status_code=status_code,
    )


@router.get("/{slug}/productos/revisar", response_class=HTMLResponse)
def revisar_propuestas(
    request: Request,
    negocio: Negocio = Depends(obtener_negocio),
    catalogo: ServicioCatalogo = Depends(servicio),
):
    return _pagina_revisar(request, negocio, catalogo)


def _lista(texto: str) -> list[str]:
    return list(dict.fromkeys(x.strip() for x in texto.split(",") if x.strip())) or [""]


def datos_desde_propuesta(campos: dict[str, str], propuesta: dict) -> DatosProducto:
    """Producto con una variante por cada talla y color, todas con las mismas unidades."""
    stock = leer_stock(campos.get("stock", ""))
    return DatosProducto(
        nombre=campos.get("nombre", ""),
        precio=leer_precio(campos.get("precio", "")),
        descripcion=propuesta.get("descripcion", ""),
        categoria=campos.get("categoria", ""),
        atributos=dict(propuesta.get("atributos") or {}),
        variantes=[
            DatosVariante(t, c, stock)
            for t in _lista(campos.get("tallas", ""))
            for c in _lista(campos.get("colores", ""))
        ],
    )


@router.post("/{slug}/productos/revisar", response_class=HTMLResponse)
async def guardar_propuestas(
    request: Request,
    negocio: Negocio = Depends(obtener_negocio),
    sesion: Session = Depends(obtener_sesion),
    catalogo: ServicioCatalogo = Depends(servicio),
):
    """Guarda las fotos revisadas que tienen precio; las que no, siguen pendientes."""
    formulario = await request.form()
    enviado, errores, guardados = {}, {}, 0
    for foto in formulario.getlist("fotos"):
        foto = str(foto)
        campos = {
            k: str(formulario.get(f"{k}-{foto}", "")).strip()
            for k in ("nombre", "categoria", "precio", "tallas", "colores", "stock")
        }
        enviado[foto] = campos
        propuesta = catalogo.propuesta(negocio, foto) if PATRON_PENDIENTE.fullmatch(foto) else None
        if propuesta is None or not campos["precio"]:
            continue
        try:
            producto = catalogo.guardar_producto(
                sesion, negocio, datos_desde_propuesta(campos, propuesta)
            )
            catalogo.adjuntar_pendiente(sesion, negocio, producto.id, foto)
            sesion.commit()
            guardados += 1
        except ErrorValidacion as exc:
            sesion.rollback()
            errores[foto] = str(exc)
    if errores:
        return _pagina_revisar(request, negocio, catalogo, enviado, errores, 422, guardados)
    if not catalogo.propuestas(negocio):
        return ir(f"/panel/{negocio.slug}/productos?guardado=lote&n={guardados}")
    # Quedan fotos sin precio: se muestran con lo que el dueño ya escribió.
    return _pagina_revisar(request, negocio, catalogo, enviado, guardados=guardados)


@router.post("/{slug}/productos/revisar/{foto}/descartar")
def descartar_propuesta(
    foto: str,
    negocio: Negocio = Depends(obtener_negocio),
    catalogo: ServicioCatalogo = Depends(servicio),
):
    try:
        catalogo.descartar_pendiente(negocio, foto)
    except ErrorValidacion as exc:
        raise HTTPException(404, str(exc)) from exc
    return ir(f"/panel/{negocio.slug}/productos/revisar?guardado=descartada")


@router.get("/{slug}/productos/nuevo", response_class=HTMLResponse)
def nuevo_producto(request: Request, negocio: Negocio = Depends(obtener_negocio)):
    return _form_producto(request, negocio)


@router.get("/{slug}/productos/{producto_id}", response_class=HTMLResponse)
def ver_producto(
    request: Request,
    producto_id: int,
    negocio: Negocio = Depends(obtener_negocio),
    sesion: Session = Depends(obtener_sesion),
):
    try:
        producto = ServicioCatalogo.obtener_producto(sesion, negocio, producto_id)
    except LookupError as exc:
        raise HTTPException(404, str(exc)) from exc
    return _form_producto(request, negocio, producto)


@router.post("/{slug}/productos")
@router.post("/{slug}/productos/{producto_id}")
def guardar_producto(
    request: Request,
    producto_id: int | None = None,
    nombre: str = Form(""),
    precio: str = Form(""),
    descripcion: str = Form(""),
    categoria: str = Form(""),
    atributos: str = Form(""),
    talla: list[str] = Form([]),
    color: list[str] = Form([]),
    stock: list[str] = Form([]),
    precio_variante: list[str] = Form([]),
    imagen_pendiente: str = Form(""),
    negocio: Negocio = Depends(obtener_negocio),
    sesion: Session = Depends(obtener_sesion),
    catalogo: ServicioCatalogo = Depends(servicio),
):
    producto = None
    try:
        if producto_id is not None:
            producto = ServicioCatalogo.obtener_producto(sesion, negocio, producto_id)
        datos = _datos_producto(
            nombre, precio, descripcion, categoria, atributos, talla, color, stock, precio_variante
        )
        producto = catalogo.guardar_producto(sesion, negocio, datos, producto_id)
        if imagen_pendiente:
            catalogo.adjuntar_pendiente(sesion, negocio, producto.id, imagen_pendiente)
    except LookupError as exc:
        raise HTTPException(404, str(exc)) from exc
    except (ErrorValidacion, ValueError) as exc:
        sesion.rollback()
        mensaje = str(exc) if isinstance(exc, ErrorValidacion) else "Revisa las variantes."
        enviado = {
            "nombre": nombre, "precio": precio, "descripcion": descripcion,
            "categoria": categoria, "atributos": atributos,
            "variantes": list(zip(talla, color, stock, precio_variante, strict=False)),
            "imagen_pendiente": imagen_pendiente,
        }  # fmt: skip
        url = None
        if imagen_pendiente:
            try:
                url = catalogo.url_pendiente(negocio, imagen_pendiente)
            except ErrorValidacion:
                enviado["imagen_pendiente"] = ""
        return _form_producto(request, negocio, producto, enviado, mensaje, 422, url)
    sesion.commit()
    return ir(f"/panel/{negocio.slug}/productos/{producto.id}?guardado=producto")


@router.post("/{slug}/productos/{producto_id}/eliminar")
def eliminar_producto(
    producto_id: int,
    negocio: Negocio = Depends(obtener_negocio),
    sesion: Session = Depends(obtener_sesion),
    catalogo: ServicioCatalogo = Depends(servicio),
):
    try:
        catalogo.eliminar_producto(sesion, negocio, producto_id)
    except LookupError as exc:
        raise HTTPException(404, str(exc)) from exc
    sesion.commit()
    return ir(f"/panel/{negocio.slug}/productos?guardado=eliminado")


@router.post("/{slug}/productos/{producto_id}/imagenes")
def subir_imagenes(
    request: Request,
    producto_id: int,
    archivos: list[UploadFile] = File(...),
    negocio: Negocio = Depends(obtener_negocio),
    sesion: Session = Depends(obtener_sesion),
    catalogo: ServicioCatalogo = Depends(servicio),
):
    try:
        for archivo in archivos:
            if archivo.filename:
                catalogo.agregar_imagen(sesion, negocio, producto_id, archivo.file.read())
    except LookupError as exc:
        raise HTTPException(404, str(exc)) from exc
    except ErrorValidacion as exc:
        sesion.rollback()
        producto = sesion.get(Producto, producto_id)
        return _form_producto(request, negocio, producto, None, str(exc), 422)
    sesion.commit()
    return ir(f"/panel/{negocio.slug}/productos/{producto_id}?guardado=fotos")


@router.post("/{slug}/imagenes/{imagen_id}/eliminar")
def eliminar_imagen(
    imagen_id: int,
    negocio: Negocio = Depends(obtener_negocio),
    sesion: Session = Depends(obtener_sesion),
    catalogo: ServicioCatalogo = Depends(servicio),
):
    try:
        producto_id = catalogo.eliminar_imagen(sesion, negocio, imagen_id)
    except LookupError as exc:
        raise HTTPException(404, str(exc)) from exc
    sesion.commit()
    return ir(f"/panel/{negocio.slug}/productos/{producto_id}?guardado=foto-eliminada")
