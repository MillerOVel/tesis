"""Recursos compartidos por las plantillas del panel y del chat: archivos estáticos con versión
(para que el navegador no use una versión vieja tras un cambio) y plantillas comunes."""

import hashlib
import re
from functools import lru_cache
from pathlib import Path

from fastapi.templating import Jinja2Templates
from markupsafe import Markup, escape

DIR_ESTATICOS = Path(__file__).parent / "static"
DIR_COMUNES = Path(__file__).parent / "plantillas_comunes"

VINETA = re.compile(r"^\s*[*\-•]\s+")
NEGRITA = re.compile(r"\*\*(.+?)\*\*")
# Enlaces en el texto ya escapado; no incluye la puntuación final ni el paréntesis de cierre.
ENLACE = re.compile(r"https?://[^\s<]+?(?=[.,;:)]?(?:\s|$|<))")


@lru_cache
def url_estatico(ruta: str) -> str:
    huella = hashlib.sha256((DIR_ESTATICOS / ruta).read_bytes()).hexdigest()[:10]
    return f"/static/{ruta}?v={huella}"


def _enlace_html(m: re.Match) -> str:
    # Texto visible corto: sin el protocolo ni la consulta (p. ej., wa.me/51987654321).
    url = m.group(0)
    visible = url.split("://", 1)[1].split("?", 1)[0].rstrip("/")
    if "/ir/whatsapp/" in url:
        visible = "Abrir WhatsApp"
    return f'<a href="{url}" target="_blank" rel="noopener">{visible}</a>'


def formato_chat(texto: str) -> Markup:
    """Texto del modelo como HTML seguro: escapa todo y solo interpreta **negrita**, viñetas al
    inicio de línea (* o -) y enlaces http(s), que abren en otra pestaña."""
    lineas = []
    for linea in str(escape(texto)).splitlines():
        linea = VINETA.sub("• ", linea)
        linea = NEGRITA.sub(r"<strong>\1</strong>", linea)
        linea = ENLACE.sub(_enlace_html, linea)
        lineas.append(linea)
    return Markup("<br>".join(lineas))


def crear_plantillas(directorio: Path) -> Jinja2Templates:
    plantillas = Jinja2Templates(directory=[directorio, DIR_COMUNES])
    plantillas.env.globals["estatico"] = url_estatico
    plantillas.env.filters["formato_chat"] = formato_chat
    return plantillas
