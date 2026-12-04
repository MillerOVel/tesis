"""Marcas de fotos y catálogo que el modelo agrega al final de su respuesta (prompt sistema_v5).

- «<<FOTOS P12 P7>>»: productos que el agente presenta; el cliente recibe sus fotos.
- «<<CATALOGO>>»: el cliente pidió el catálogo o ver más modelos; el sistema agrega el enlace.

Las marcas nunca llegan al cliente: se quitan aunque estén incompletas o mal escritas. La marca de
derivación al dueño se lee aparte (app.avisos.derivacion).
"""

import re
from dataclasses import dataclass

_FOTOS = re.compile(r"<<\s*FOTOS?\b(?P<cuerpo>[^<>]*)>>", re.IGNORECASE)
_CATALOGO = re.compile(r"<<\s*CAT[AÁ]LOGO\s*>>", re.IGNORECASE)
# Marca cortada al final (p. ej., por el límite de tokens de salida).
_TRUNCA = re.compile(r"<<[^<>]*$")
_CODIGO = re.compile(r"\bP?(\d+)\b", re.IGNORECASE)


@dataclass(frozen=True)
class Marcas:
    fotos: tuple[int, ...] = ()
    catalogo: bool = False


def extraer(texto: str) -> tuple[str, Marcas]:
    """Devuelve el texto sin las marcas, los códigos de producto marcados (sin repetir, en
    orden) y si se pidió el catálogo."""
    ids: list[int] = []
    for m in _FOTOS.finditer(texto):
        for codigo in _CODIGO.findall(m.group("cuerpo")):
            if int(codigo) not in ids:
                ids.append(int(codigo))
    catalogo = _CATALOGO.search(texto) is not None
    limpio = _TRUNCA.sub("", _CATALOGO.sub("", _FOTOS.sub("", texto)))
    limpio = re.sub(r"[ \t]+\n", "\n", limpio)
    limpio = re.sub(r"\n{3,}", "\n\n", limpio).strip()
    return limpio, Marcas(tuple(ids), catalogo)


def nuevas(ids: tuple[int, ...], enviadas: set[int]) -> tuple[int, ...]:
    """Códigos cuyas fotos aún no se enviaron en la conversación: el cliente no recibe dos
    veces la misma foto aunque el modelo la vuelva a marcar."""
    return tuple(i for i in ids if i not in enviadas)


def marca_fotos(ids: list[int]) -> str:
    """Marca que se repone en el historial para que el modelo sepa qué fotos ya envió."""
    return "<<FOTOS " + " ".join(f"P{i}" for i in ids) + ">>"
