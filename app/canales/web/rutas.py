"""Canal de chat web (página con HTMX), uno por negocio: /chat/{slug}.

El mensaje del cliente se pinta en el navegador al enviarlo; el servidor devuelve solo la
respuesta del asistente. Con `metricas=1` (vista previa del panel) la respuesta muestra además
tiempo, tokens y costo; los clientes no los ven.
"""

import re
from datetime import UTC, datetime, timedelta, timezone
from pathlib import Path

from fastapi import APIRouter, File, Form, HTTPException, Request, UploadFile
from fastapi.responses import HTMLResponse, RedirectResponse
from markupsafe import Markup, escape
from sqlalchemy import select

from app.datos.modelos import Negocio
from app.interfaz import crear_plantillas
from app.vision.imagenes import ImagenInvalida

plantillas = crear_plantillas(Path(__file__).parent / "plantillas")
router = APIRouter()

CANAL = "web"
HORA_LIMA = timezone(timedelta(hours=-5))
VINETA = re.compile(r"^\s*[*\-•]\s+")
NEGRITA = re.compile(r"\*\*(.+?)\*\*")


def formato_chat(texto: str) -> Markup:
    """Texto del modelo como HTML seguro: escapa todo y solo interpreta **negrita** y
    viñetas al inicio de línea (* o -)."""
    lineas = []
    for linea in str(escape(texto)).splitlines():
        linea = VINETA.sub("• ", linea)
        lineas.append(NEGRITA.sub(r"<strong>\1</strong>", linea))
    return Markup("<br>".join(lineas))


def iniciales(nombre: str) -> str:
    palabras = [p for p in re.split(r"\s+", nombre.strip()) if p[:1].isalnum()]
    return "".join(p[0] for p in palabras[:2]).upper() or "?"


plantillas.env.filters["formato_chat"] = formato_chat
plantillas.env.filters["iniciales"] = iniciales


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
