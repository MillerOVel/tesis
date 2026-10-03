import os
from pathlib import Path

import pytest
from sqlalchemy import create_engine
from sqlalchemy.pool import StaticPool

from app.config import cargar_configuracion
from app.datos.db import crear_fabrica_sesiones
from app.datos.modelos import Base

RAIZ = Path(__file__).resolve().parent.parent


@pytest.fixture
def config():
    """Configuración real del repositorio con el proveedor falso (sin llamadas a la API)."""
    c = cargar_configuracion(RAIZ / "config")
    return c.model_copy(
        update={
            "generacion": c.generacion.model_copy(update={"proveedor": "falso", "modelo": "falso"})
        }
    )


@pytest.fixture
def sesiones():
    """SQLite en memoria; con TEST_DATABASE_URL se usa esa base (Postgres en la CI)."""
    url = os.environ.get("TEST_DATABASE_URL")
    if url:
        motor = create_engine(url)
    else:
        motor = create_engine(
            "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
        )
    Base.metadata.drop_all(motor)
    Base.metadata.create_all(motor)
    yield crear_fabrica_sesiones(motor)
    Base.metadata.drop_all(motor)
    motor.dispose()
