"""Canal de chat web (página con HTMX), uno por negocio: /chat/{slug}."""

from pathlib import Path

from fastapi import APIRouter, Form, HTTPException, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy import select

from app.datos.modelos import Negocio

plantillas = Jinja2Templates(directory=Path(__file__).parent / "plantillas")
router = APIRouter()

CANAL = "web"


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
    return plantillas.TemplateResponse(request, "chat.html", {"negocio": _negocio(request, slug)})


@router.post("/chat/{slug}", response_class=HTMLResponse)
def enviar_mensaje(
    request: Request,
    slug: str,
    texto: str = Form(..., min_length=1, max_length=2000),
    conversacion_id: str = Form(""),
) -> HTMLResponse:
    negocio = _negocio(request, slug)
    resultado = request.app.state.motor.responder(
        negocio.id, texto.strip(), CANAL, conversacion_id or None
    )
    return plantillas.TemplateResponse(
        request,
        "_intercambio.html",
        {"texto_cliente": texto.strip(), "resultado": resultado},
    )
