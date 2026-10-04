"""Recursos compartidos por las plantillas del panel y del chat: archivos estáticos con versión
(para que el navegador no use una versión vieja tras un cambio) y plantillas comunes."""

import hashlib
from functools import lru_cache
from pathlib import Path

from fastapi.templating import Jinja2Templates

DIR_ESTATICOS = Path(__file__).parent / "static"
DIR_COMUNES = Path(__file__).parent / "plantillas_comunes"


@lru_cache
def url_estatico(ruta: str) -> str:
    huella = hashlib.sha256((DIR_ESTATICOS / ruta).read_bytes()).hexdigest()[:10]
    return f"/static/{ruta}?v={huella}"


def crear_plantillas(directorio: Path) -> Jinja2Templates:
    plantillas = Jinja2Templates(directory=[directorio, DIR_COMUNES])
    plantillas.env.globals["estatico"] = url_estatico
    return plantillas
