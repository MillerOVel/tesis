"""Lectura de la marca de derivación que el modelo agrega al final de su respuesta.

Formato (prompt sistema_v4): una línea «<<DERIVAR motivo | resumen>>», con motivo "compra" o
"consulta". La marca nunca llega al cliente: se quita aunque esté incompleta o mal escrita.
"""

import re
from dataclasses import dataclass
from urllib.parse import quote

MOTIVOS = ("compra", "consulta")

_MARCA = re.compile(r"<<\s*DERIVAR\b(?P<cuerpo>[^>]*)>>", re.IGNORECASE)
# Marca cortada (p. ej., por el límite de tokens de salida): desde «<<DERIVAR» hasta el final.
_MARCA_TRUNCA = re.compile(r"<<\s*DERIVAR\b[^>]*$", re.IGNORECASE)


@dataclass(frozen=True)
class Derivacion:
    motivo: str
    resumen: str


def extraer(texto: str) -> tuple[str, Derivacion | None]:
    """Devuelve el texto sin la marca y la derivación leída (None si no hay una válida).

    Con varias marcas se usa la última; "compra" prevalece sobre "consulta".
    """
    derivaciones = []
    for m in _MARCA.finditer(texto):
        motivo, _, resumen = m.group("cuerpo").partition("|")
        motivo = motivo.strip().lower()
        if motivo in MOTIVOS:
            derivaciones.append(Derivacion(motivo, " ".join(resumen.split())[:500]))
    limpio = _MARCA_TRUNCA.sub("", _MARCA.sub("", texto))
    limpio = re.sub(r"\n{3,}", "\n\n", limpio).strip()
    if not derivaciones:
        return limpio, None
    compras = [d for d in derivaciones if d.motivo == "compra"]
    return limpio, (compras or derivaciones)[-1]


def leer_whatsapp(texto: str) -> str | None:
    """Número de WhatsApp en formato internacional, solo dígitos (51987654321).

    Acepta espacios, guiones y el prefijo +. Un celular peruano de 9 dígitos recibe el 51.
    Vacío → None. Lanza ValueError si no parece un número válido.
    """
    digitos = re.sub(r"[\s\-().]", "", texto or "").removeprefix("+")
    if not digitos:
        return None
    if not digitos.isdigit():
        raise ValueError("Escribe solo el número, por ejemplo 987 654 321.")
    if len(digitos) == 9 and digitos.startswith("9"):
        digitos = "51" + digitos
    if not 10 <= len(digitos) <= 15:
        raise ValueError("El número no parece válido: revisa que tenga 9 dígitos.")
    return digitos


def enlace_whatsapp(numero: str, texto: str) -> str:
    """Enlace que abre un chat con el número y el mensaje ya escrito (wa.me)."""
    return f"https://wa.me/{numero}?text={quote(texto, safe='')}"
