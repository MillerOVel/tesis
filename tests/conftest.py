import os
from decimal import Decimal
from pathlib import Path

import pytest
from sqlalchemy import create_engine, text
from sqlalchemy.pool import StaticPool

from app.catalogo.servicio import DatosProducto, DatosVariante, ServicioCatalogo
from app.config import cargar_configuracion
from app.datos.db import crear_fabrica_sesiones
from app.datos.modelos import Base
from app.recuperacion.codificadores import CodificadorFalso
from app.recuperacion.indexador import Indexador
from app.recuperacion.vectorial import RecuperadorVectorial
from app.vision.codificadores import CodificadorImagenFalso

RAIZ = Path(__file__).resolve().parent.parent


@pytest.fixture
def config():
    """Configuración real del repositorio con proveedor y codificador falsos (sin red)."""
    c = cargar_configuracion(RAIZ / "config")
    return c.model_copy(
        update={
            "generacion": c.generacion.model_copy(update={"proveedor": "falso", "modelo": "falso"}),
            "recuperacion": c.recuperacion.model_copy(update={"modelo_embeddings_texto": "falso"}),
            "vision": c.vision.model_copy(update={"modelo_embeddings_imagen": "falso"}),
        }
    )


@pytest.fixture
def sesiones():
    """SQLite en memoria; con TEST_DATABASE_URL se usa esa base (Postgres + pgvector en la CI)."""
    url = os.environ.get("TEST_DATABASE_URL")
    if url:
        motor = create_engine(url)
        with motor.begin() as conexion:
            conexion.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))
    else:
        motor = create_engine(
            "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
        )
    Base.metadata.drop_all(motor)
    Base.metadata.create_all(motor)
    yield crear_fabrica_sesiones(motor)
    Base.metadata.drop_all(motor)
    motor.dispose()


@pytest.fixture
def codificador():
    return CodificadorFalso()


@pytest.fixture
def recuperador(codificador):
    return RecuperadorVectorial(codificador)


@pytest.fixture
def codificador_imagen():
    return CodificadorImagenFalso()


@pytest.fixture
def catalogo(codificador, codificador_imagen, tmp_path):
    return ServicioCatalogo(Indexador(codificador, codificador_imagen), tmp_path / "medios")


def _producto(nombre, precio, categoria, descripcion, variantes, **atributos):
    return DatosProducto(
        nombre=nombre,
        precio=Decimal(precio),
        categoria=categoria,
        descripcion=descripcion,
        atributos=atributos,
        variantes=[DatosVariante(*v) for v in variantes],
    )


@pytest.fixture
def tienda(sesiones, catalogo):
    """Negocio de prueba con tres productos y dos políticas. Devuelve su id."""
    with sesiones() as s:
        negocio = catalogo.crear_negocio(s, "Tienda Prueba", "cercano, tutea")
        catalogo.guardar_producto(s, negocio, _producto(
            "Polo básico cuello redondo", "39.90", "polos", "Polo de algodón peinado",
            [("M", "negro", 3), ("L", "negro", 0), ("S", "blanco", 5, Decimal("35.00"))],
            material="algodón",
        ))  # fmt: skip
        catalogo.guardar_producto(s, negocio, _producto(
            "Jean skinny tiro alto", "89.00", "jeans", "Jean elástico azul oscuro",
            [("28", "azul", 2), ("30", "azul", 1)], material="denim",
        ))  # fmt: skip
        catalogo.guardar_producto(s, negocio, _producto(
            "Vestido floral de verano", "75.00", "vestidos", "Vestido corto estampado de flores",
            [("S", "rosado", 4)], tela="viscosa",
        ))  # fmt: skip
        catalogo.guardar_politica(s, negocio, "envio", "Envíos a todo Lima en 48 horas, S/ 10.")
        catalogo.guardar_politica(s, negocio, "pago", "Yape, Plin y transferencia.")
        s.commit()
        return negocio.id
