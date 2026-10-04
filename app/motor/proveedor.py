"""Interfaz de proveedor de modelos de lenguaje (intercambiable: Gemini, GPT-4o, falso)."""

from dataclasses import dataclass
from typing import Literal, Protocol

Rol = Literal["cliente", "agente"]


@dataclass(frozen=True)
class Turno:
    rol: Rol
    texto: str


@dataclass(frozen=True)
class RespuestaLLM:
    texto: str
    tokens_entrada: int
    # Incluye los tokens de razonamiento.
    tokens_salida: int
    tokens_razonamiento: int
    version_reportada: str | None


class ErrorProveedor(RuntimeError):
    """Falla al llamar al proveedor (red, cuota, respuesta vacía o bloqueada)."""


Resolucion = Literal["baja", "media", "alta"]


class ProveedorLLM(Protocol):
    nombre: str

    def generar(
        self,
        sistema: str,
        turnos: list[Turno],
        *,
        modelo: str,
        temperatura: float,
        max_tokens_salida: int,
    ) -> RespuestaLLM: ...

    def generar_json_con_imagen(
        self,
        instrucciones: str,
        imagen: bytes,
        tipo_mime: str,
        esquema: dict,
        *,
        modelo: str,
        temperatura: float,
        max_tokens_salida: int,
        resolucion: Resolucion,
    ) -> RespuestaLLM:
        """Analiza una imagen y devuelve JSON (en `texto`) que cumple `esquema` (JSON Schema)."""
        ...
