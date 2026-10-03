"""Punto de entrada de la aplicación web: `uvicorn app.main:crear_app --factory`."""

from fastapi import FastAPI
from sqlalchemy.orm import sessionmaker

from app.canales.web.rutas import router as router_web
from app.config import Configuracion, cargar_configuracion
from app.datos.db import crear_fabrica_sesiones, crear_motor
from app.motor.fabrica import crear_proveedor
from app.motor.proveedor import ProveedorLLM
from app.motor.servicio import MotorConversacional


def crear_app(
    config: Configuracion | None = None,
    proveedor: ProveedorLLM | None = None,
    sesiones: sessionmaker | None = None,
) -> FastAPI:
    config = config or cargar_configuracion()
    app = FastAPI(title="Vende PMV")
    app.state.motor = MotorConversacional(
        config,
        proveedor or crear_proveedor(config.generacion),
        sesiones or crear_fabrica_sesiones(crear_motor()),
    )
    app.include_router(router_web)

    @app.get("/salud")
    def salud() -> dict:
        return {"estado": "ok", "huella_config": config.huella}

    return app
