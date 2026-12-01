"""Punto de entrada de la aplicación web: `uvicorn app.main:crear_app --factory`."""

import logging
import os
import time
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import sessionmaker

from app.avisos.base import Notificador
from app.avisos.servicio import ServicioAvisos
from app.canales.api.rutas import router as router_api
from app.canales.telegram.bot import TelegramAPI
from app.canales.telegram.notificador import NotificadorTelegram
from app.canales.web.rutas import router as router_web
from app.catalogo.servicio import ServicioCatalogo
from app.config import Configuracion, cargar_configuracion
from app.datos.db import crear_fabrica_sesiones, crear_motor
from app.interfaz import DIR_ESTATICOS
from app.motor.fabrica import crear_proveedor
from app.motor.proveedor import ProveedorLLM
from app.motor.servicio import MotorConversacional
from app.panel.rutas import router as router_panel
from app.recuperacion.base import CodificadorTexto
from app.recuperacion.codificadores import crear_codificador
from app.recuperacion.indexador import Indexador
from app.recuperacion.vectorial import RecuperadorVectorial
from app.vision.analizador import AnalizadorLLM
from app.vision.base import CodificadorImagen
from app.vision.codificadores import crear_codificador_imagen
from app.vision.servicio import ComponenteVision

log = logging.getLogger(__name__)


def crear_notificador() -> Notificador | None:
    """Avisos al dueño por el bot de Telegram si hay token; si no, solo quedan en el panel."""
    token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
    return NotificadorTelegram(TelegramAPI(token)) if token else None


def crear_app(
    config: Configuracion | None = None,
    proveedor: ProveedorLLM | None = None,
    sesiones: sessionmaker | None = None,
    codificador: CodificadorTexto | None = None,
    dir_medios: Path | None = None,
    codificador_imagen: CodificadorImagen | None = None,
    avisos: ServicioAvisos | None = None,
) -> FastAPI:
    config = config or cargar_configuracion()
    sesiones = sesiones or crear_fabrica_sesiones(crear_motor())
    codificador = codificador or crear_codificador(config.recuperacion.modelo_embeddings_texto)
    codificador_imagen = codificador_imagen or crear_codificador_imagen(
        config.vision.modelo_embeddings_imagen
    )
    proveedor = proveedor or crear_proveedor(config.generacion)
    dir_medios = Path(dir_medios or os.environ.get("VENDE_MEDIOS_DIR", "datos_locales/medios"))
    dir_medios.mkdir(parents=True, exist_ok=True)
    analizador = AnalizadorLLM(config, proveedor)
    url_publica = os.environ.get("VENDE_URL_PUBLICA") or None
    avisos = avisos or ServicioAvisos(
        config.agente.derivacion, sesiones, crear_notificador(), url_publica
    )

    @asynccontextmanager
    async def ciclo_de_vida(app: FastAPI):
        # Carga los modelos de embeddings antes de atender al primer cliente: si se cargan
        # con la primera consulta, esa respuesta tarda varios segundos más (D1.3).
        inicio = time.perf_counter()
        codificador.precargar()
        if config.vision.habilitada:
            codificador_imagen.precargar()
        log.info("Modelos precargados en %.1f s", time.perf_counter() - inicio)
        yield

    app = FastAPI(title="Vende PMV", lifespan=ciclo_de_vida)
    app.state.config = config
    app.state.sesiones = sesiones
    app.state.analizador = analizador
    app.state.avisos = avisos
    app.state.url_publica = url_publica
    app.state.catalogo = ServicioCatalogo(Indexador(codificador, codificador_imagen), dir_medios)
    app.state.motor = MotorConversacional(
        config,
        proveedor,
        sesiones,
        RecuperadorVectorial(codificador),
        ComponenteVision(config.vision, analizador, codificador_imagen),
        dir_medios,
        avisos,
        url_publica,
    )
    app.include_router(router_web)
    app.include_router(router_api)
    app.include_router(router_panel)
    app.mount("/medios", StaticFiles(directory=dir_medios), name="medios")
    app.mount("/static", StaticFiles(directory=DIR_ESTATICOS), name="static")

    @app.get("/salud")
    def salud() -> dict:
        return {"estado": "ok", "huella_config": config.huella}

    return app
