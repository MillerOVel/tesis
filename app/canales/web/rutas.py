"""Canal de chat web (página con HTMX), uno por negocio: /chat/{slug}; y catálogo web público
generado con los productos del panel: /catalogo/{slug}.

El mensaje del cliente se pinta en el navegador al enviarlo; el servidor devuelve solo la
respuesta del asistente. Con `metricas=1` (vista previa del panel) la respuesta muestra además
tiempo, tokens y costo; los clientes no los ven.
"""

import re
from datetime import UTC, datetime, timedelta, timezone
from pathlib import Path
from string import Template

from fastapi import APIRouter, File, Form, HTTPException, Request, UploadFile
from fastapi.responses import HTMLResponse, RedirectResponse, Response
from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.avisos.derivacion import enlace_whatsapp
from app.catalogo import publico
from app.datos.modelos import Aviso, ClicWhatsapp, Negocio, Producto
from app.interfaz import crear_plantillas, formato_chat  # noqa: F401 (lo usan las pruebas)
from app.recuperacion.indexador import ETIQUETAS_POLITICA
from app.vision.imagenes import ImagenInvalida

plantillas = crear_plantillas(Path(__file__).parent / "plantillas")
router = APIRouter()

CANAL = "web"
HORA_LIMA = timezone(timedelta(hours=-5))


def iniciales(nombre: str) -> str:
    palabras = [p for p in re.split(r"\s+", nombre.strip()) if p[:1].isalnum()]
    return "".join(p[0] for p in palabras[:2]).upper() or "?"


plantillas.env.filters["iniciales"] = iniciales
plantillas.env.globals["publico"] = publico


def _negocio(request: Request, slug: str) -> Negocio:
    with request.app.state.sesiones() as sesion:
        negocio = sesion.scalar(select(Negocio).where(Negocio.slug == slug))
    if negocio is None:
        raise HTTPException(404, "Negocio no encontrado")
    return negocio


@router.get("/")
def inicio() -> RedirectResponse:
    return RedirectResponse("/panel", status_code=307)


@router.get("/chat/{slug}", response_class=HTMLResponse)
def pagina_chat(request: Request, slug: str) -> HTMLResponse:
    return plantillas.TemplateResponse(
        request,
        "chat.html",
        {
            "negocio": _negocio(request, slug),
            "metricas": request.query_params.get("metricas") == "1",
        },
    )


@router.post("/chat/{slug}", response_class=HTMLResponse)
def enviar_mensaje(
    request: Request,
    slug: str,
    texto: str = Form("", max_length=2000),
    conversacion_id: str = Form(""),
    metricas: str = Form(""),
    imagen: UploadFile | None = File(None),
) -> HTMLResponse:
    negocio = _negocio(request, slug)
    contenido = imagen.file.read() if imagen is not None and imagen.filename else None
    texto = texto.strip()
    if not texto and contenido is None:
        raise HTTPException(422, "Escribe un mensaje o adjunta una foto")
    hora = datetime.now(UTC).astimezone(HORA_LIMA).strftime("%H:%M")
    try:
        resultado = request.app.state.motor.responder(
            negocio.id, texto, CANAL, conversacion_id or None, imagen=contenido
        )
    except ImagenInvalida as exc:
        # 200 para que HTMX muestre el aviso en el chat.
        return plantillas.TemplateResponse(
            request, "_intercambio.html", {"error": str(exc), "hora": hora}
        )
    return plantillas.TemplateResponse(
        request,
        "_intercambio.html",
        {"resultado": resultado, "metricas": metricas == "1", "hora": hora},
    )


@router.get("/catalogo/{slug}", response_class=HTMLResponse)
def pagina_catalogo(request: Request, slug: str) -> HTMLResponse:
    """Catálogo web del negocio, generado a partir de sus productos: fotos, precios, tallas y
    colores con existencias, y políticas. Se puede imprimir o guardar como PDF."""
    with request.app.state.sesiones() as sesion:
        negocio = sesion.scalar(
            select(Negocio)
            .where(Negocio.slug == slug)
            .options(
                selectinload(Negocio.productos).selectinload(Producto.variantes),
                selectinload(Negocio.productos).selectinload(Producto.imagenes),
                selectinload(Negocio.politicas),
            )
        )
        if negocio is None:
            raise HTTPException(404, "Negocio no encontrado")
        url_publica = request.app.state.url_publica
        con_foto = [p for p in negocio.productos if p.imagenes]

        def pedir(producto: Producto) -> str | None:
            if not negocio.whatsapp:
                return None
            return publico.enlace_pedido(None, negocio.slug, "producto", producto=producto.id)

        return plantillas.TemplateResponse(
            request,
            "catalogo.html",
            {
                "negocio": negocio,
                "grupos": publico.por_categoria(negocio.productos),
                "politicas": [
                    (ETIQUETAS_POLITICA.get(p.tipo, p.tipo), p.texto)
                    for p in negocio.politicas
                    if p.texto.strip()
                ],
                "pedir": pedir,
                "whatsapp": publico.enlace_pedido(None, negocio.slug, "catalogo")
                if negocio.whatsapp
                else None,
                "hoy": datetime.now(UTC).astimezone(HORA_LIMA).strftime("%d/%m/%Y"),
                "url_publica": url_publica,
                "imagen_portada": f"/medios/{con_foto[0].imagenes[0].ruta}" if con_foto else None,
            },
        )


# Agentes que piden un enlace para armar su vista previa (no son clics de personas).
ROBOTS = re.compile(r"bot|crawler|spider|preview|facebookexternalhit|^whatsapp/", re.IGNORECASE)


@router.get("/ir/whatsapp/{slug}")
def ir_a_whatsapp(
    request: Request, slug: str, origen: str = "", producto: int | None = None, aviso: str = ""
) -> Response:
    """Registra el clic y redirige al WhatsApp del negocio con el mensaje ya escrito. El texto
    lo arma el servidor a partir del producto o del aviso, nunca de la dirección."""
    with request.app.state.sesiones() as sesion:
        negocio = sesion.scalar(select(Negocio).where(Negocio.slug == slug))
        if negocio is None:
            raise HTTPException(404, "Negocio no encontrado")
        if not negocio.whatsapp:
            return RedirectResponse(f"/catalogo/{slug}", status_code=302)
        clic = ClicWhatsapp(negocio_id=negocio.id, origen=origen)
        if origen == "producto":
            prod = sesion.get(Producto, producto) if producto else None
            if prod is None or prod.negocio_id != negocio.id:
                raise HTTPException(404, "Producto no encontrado")
            clic.producto_id = prod.id
            texto = f"Hola, me interesa «{prod.nombre}» del catálogo de {negocio.nombre}"
        elif origen == "aviso":
            fila = sesion.scalar(
                select(Aviso).where(Aviso.negocio_id == negocio.id, Aviso.codigo == aviso[:8])
            )
            if fila is None:
                raise HTTPException(404, "Aviso no encontrado")
            clic.aviso_id = fila.id
            plantilla = request.app.state.config.agente.derivacion.texto_whatsapp
            texto = Template(plantilla).safe_substitute(negocio=negocio.nombre, codigo=fila.codigo)
        elif origen == "catalogo":
            texto = f"Hola, vi el catálogo de {negocio.nombre}"
        else:
            raise HTTPException(404, "Enlace no válido")
        if not ROBOTS.search(request.headers.get("user-agent", "")):
            sesion.add(clic)
            sesion.commit()
        return RedirectResponse(enlace_whatsapp(negocio.whatsapp, texto.strip()), status_code=302)
