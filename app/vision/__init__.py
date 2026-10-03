"""Componente de visión (foto del cliente → atributos/embedding). Implementación en el sprint 2."""

from dataclasses import dataclass, field
from typing import Protocol


@dataclass(frozen=True)
class AnalisisImagen:
    descripcion: str
    atributos: dict[str, str] = field(default_factory=dict)


class AnalizadorImagen(Protocol):
    def analizar(self, imagen: bytes, tipo_mime: str) -> AnalisisImagen: ...
