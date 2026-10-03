"""Punto de entrada de la aplicación web: `uvicorn app.main:crear_app --factory`."""

import os
from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import sessionmaker

from app.canales.web.rutas import router as router_web
from app.catalogo.servicio import ServicioCatalogo
from app.config import Configuracion, cargar_configuracion
from app.datos.db import crear_fabrica_sesiones, crear_motor
from app.motor.fabrica import crear_proveedor
from app.motor.proveedor import ProveedorLLM
from app.motor.servicio import MotorConversacional
from app.panel.rutas import router as router_panel
from app.recuperacion.base import CodificadorTexto
from app.recuperacion.codificadores import crear_codificador
from app.recuperacion.indexador import Indexador
from app.recuperacion.vectorial import RecuperadorVectorial


def crear_app(
    config: Configuracion | None = None,
    proveedor: ProveedorLLM | None = None,
    sesiones: sessionmaker | None = None,
    codificador: CodificadorTexto | None = None,
    dir_medios: Path | None = None,
) -> FastAPI:
    config = config or cargar_configuracion()
    sesiones = sesiones or crear_fabrica_sesiones(crear_motor())
    codificador = codificador or crear_codificador(config.recuperacion.modelo_embeddings_texto)
    dir_medios = Path(dir_medios or os.environ.get("VENDE_MEDIOS_DIR", "datos_locales/medios"))
    dir_medios.mkdir(parents=True, exist_ok=True)

    app = FastAPI(title="Vende PMV")
    app.state.config = config
    app.state.sesiones = sesiones
    app.state.catalogo = ServicioCatalogo(Indexador(codificador), dir_medios)
    app.state.motor = MotorConversacional(
        config,
        proveedor or crear_proveedor(config.generacion),
        sesiones,
        RecuperadorVectorial(codificador),
    )
    app.include_router(router_web)
    app.include_router(router_panel)
    app.mount("/medios", StaticFiles(directory=dir_medios), name="medios")

    @app.get("/salud")
    def salud() -> dict:
        return {"estado": "ok", "huella_config": config.huella}

    return app
