"""Canal de chat web (página con HTMX), uno por negocio: /chat/{slug}."""

from pathlib import Path

from fastapi import APIRouter, File, Form, HTTPException, Request, UploadFile
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy import select

from app.datos.modelos import Mensaje, Negocio
from app.vision.imagenes import ImagenInvalida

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
    texto: str = Form("", max_length=2000),
    conversacion_id: str = Form(""),
    imagen: UploadFile | None = File(None),
) -> HTMLResponse:
    negocio = _negocio(request, slug)
    contenido = imagen.file.read() if imagen is not None and imagen.filename else None
    texto = texto.strip()
    if not texto and contenido is None:
        raise HTTPException(422, "Escribe un mensaje o adjunta una foto")
    try:
        resultado = request.app.state.motor.responder(
            negocio.id, texto, CANAL, conversacion_id or None, imagen=contenido
        )
    except ImagenInvalida as exc:
        # 200 para que HTMX muestre el aviso en el chat.
        return plantillas.TemplateResponse(request, "_intercambio.html", {"error": str(exc)})
    url_foto = None
    if contenido is not None:
        with request.app.state.sesiones() as sesion:
            ruta = sesion.scalar(
                select(Mensaje.imagen_ruta).where(
                    Mensaje.id == resultado.registro.mensaje_cliente_id
                )
            )
        url_foto = f"/medios/{ruta}" if ruta else None
    return plantillas.TemplateResponse(
        request,
        "_intercambio.html",
        {
            "texto_cliente": texto,
            "resultado": resultado,
            "hay_foto": contenido is not None,
            "url_foto": url_foto,
        },
    )
