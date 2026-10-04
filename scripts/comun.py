"""Construcción de los servicios a partir de la configuración y las variables de entorno."""

import os
from pathlib import Path

from app.catalogo.servicio import ServicioCatalogo
from app.config import cargar_configuracion
from app.datos.db import crear_fabrica_sesiones, crear_motor
from app.recuperacion.codificadores import crear_codificador
from app.recuperacion.indexador import Indexador
from app.vision.codificadores import crear_codificador_imagen


def dir_medios() -> Path:
    return Path(os.environ.get("VENDE_MEDIOS_DIR", "datos_locales/medios"))


def servicios():
    config = cargar_configuracion()
    indexador = Indexador(
        crear_codificador(config.recuperacion.modelo_embeddings_texto),
        crear_codificador_imagen(config.vision.modelo_embeddings_imagen),
    )
    return (
        crear_fabrica_sesiones(crear_motor()),
        ServicioCatalogo(indexador, dir_medios()),
        indexador,
    )
