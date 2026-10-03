"""Canal de chat web (página con HTMX)."""

from pathlib import Path

from fastapi import APIRouter, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

plantillas = Jinja2Templates(directory=Path(__file__).parent / "plantillas")
router = APIRouter()

CANAL = "web"


@router.get("/", response_class=HTMLResponse)
def pagina_chat(request: Request) -> HTMLResponse:
    return plantillas.TemplateResponse(request, "chat.html", {})


@router.post("/chat", response_class=HTMLResponse)
def enviar_mensaje(
    request: Request,
    texto: str = Form(..., min_length=1, max_length=2000),
    conversacion_id: str = Form(""),
) -> HTMLResponse:
    motor = request.app.state.motor
    resultado = motor.responder(texto.strip(), CANAL, conversacion_id or None)
    return plantillas.TemplateResponse(
        request,
        "_intercambio.html",
        {"texto_cliente": texto.strip(), "resultado": resultado},
    )
