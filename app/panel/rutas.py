"""Rutas del panel sin código. Los formularios funcionan sin JavaScript (redirección después
de guardar); con HTMX, guardan sin recargar y muestran un aviso."""

import json
import logging
import os
from collections.abc import Iterator
from pathlib import Path

from fastapi import APIRouter, Depends, File, Form, HTTPException, Request, UploadFile
from fastapi.responses import HTMLResponse, RedirectResponse, Response
from sqlalchemy.orm import Session

from app.catalogo.servicio import (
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
from app.datos.modelos import Negocio, Producto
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
}
plantillas.env.globals["avisos"] = AVISOS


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
    ]  # fmt: skip


# Catálogo ---------------------------------------------------------------------------------
@router.get("/{slug}/productos", response_class=HTMLResponse)
def ver_productos(request: Request, negocio: Negocio = Depends(obtener_negocio)):
    categorias = sorted({p.categoria.strip().lower() for p in negocio.productos if p.categoria})
    return plantillas.TemplateResponse(
        request, "productos.html", {"negocio": negocio, "categorias": categorias}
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
    contenido = archivo.file.read()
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
