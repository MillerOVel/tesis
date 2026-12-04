"""API JSON de mensajes para los canales externos (bot de Telegram) y los scripts de prueba.

Igual que el chat web, es pública: atiende a los clientes del negocio en el entorno controlado.
"""

from dataclasses import asdict

from fastapi import APIRouter, File, Form, HTTPException, Request, UploadFile
from sqlalchemy import select

from app.avisos.servicio import ServicioAvisos
from app.datos.modelos import Negocio
from app.vision.imagenes import ImagenInvalida

router = APIRouter(prefix="/api")

# "carga": conversaciones de la prueba de carga (D1.4), separables en el registro.
CANALES = ("api", "telegram", "carga")


def _negocio(request: Request, slug: str) -> Negocio:
    with request.app.state.sesiones() as sesion:
        negocio = sesion.scalar(select(Negocio).where(Negocio.slug == slug))
    if negocio is None:
        raise HTTPException(404, "Negocio no encontrado")
    return negocio


@router.post("/avisos/vincular")
def vincular_dueno(
    request: Request,
    codigo: str = Form("", max_length=80),
    destino: str = Form("", max_length=32),
) -> dict:
    """Registra el chat del dueño (Telegram) con el código de un solo uso del panel. El código
    es la credencial: 128 bits aleatorios, vence a los 30 minutos y se borra al usarse."""
    with request.app.state.sesiones() as sesion:
        negocio = ServicioAvisos.vincular(sesion, codigo, destino)
        if negocio is None:
            raise HTTPException(404, "Código inválido o vencido")
        sesion.commit()
        return {"negocio": negocio.nombre}


@router.get("/{slug}")
def ver_negocio(request: Request, slug: str) -> dict:
    negocio = _negocio(request, slug)
    return {"slug": negocio.slug, "nombre": negocio.nombre}


@router.post("/{slug}/mensajes")
def enviar_mensaje(
    request: Request,
    slug: str,
    texto: str = Form("", max_length=2000),
    canal: str = Form("api"),
    conversacion_id: str = Form(""),
    ref_externa: str = Form("", max_length=64),
    nueva: bool = Form(False),
    imagen: UploadFile | None = File(None),
) -> dict:
    """Responde un mensaje. La conversación se indica con `conversacion_id` o, en un canal
    externo, con `ref_externa` (el chat). `nueva` empieza otra conversación; sin texto ni
    foto solo la crea (el cliente reinició el chat)."""
    if canal not in CANALES:
        raise HTTPException(422, f"Canal desconocido: {canal}")
    negocio = _negocio(request, slug)
    motor = request.app.state.motor
    if ref_externa and not conversacion_id:
        conversacion_id = motor.conversacion_externa(negocio.id, canal, ref_externa, nueva)
    contenido = imagen.file.read() if imagen is not None and imagen.filename else None
    texto = texto.strip()
    if not texto and contenido is None:
        if nueva and conversacion_id:
            return {"conversacion_id": conversacion_id, "texto": None}
        raise HTTPException(422, "Escribe un mensaje o adjunta una foto")
    try:
        resultado = motor.responder(
            negocio.id, texto, canal, conversacion_id or None, imagen=contenido
        )
    except ImagenInvalida as exc:
        raise HTTPException(422, str(exc)) from exc
    registro = resultado.registro
    return {
        "conversacion_id": resultado.conversacion_id,
        "texto": resultado.texto,
        "resultado": registro.resultado,
        "t_total_ms": registro.t_total_ms,
        "tokens_entrada": registro.tokens_entrada,
        "tokens_salida": registro.tokens_salida,
        "costo_pen": registro.costo_pen,
        # Fotos que el canal envía después del texto: nombre, precio, ruta y enlace.
        "productos": [asdict(p) for p in resultado.productos],
    }
