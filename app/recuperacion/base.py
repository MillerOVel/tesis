"""Componente de recuperación (RAG sobre el catálogo). Implementación real en el sprint 1."""

from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class Fragmento:
    """Dato del catálogo o de las políticas del negocio entregado al modelo como contexto."""

    fuente: str
    texto: str
    puntaje: float


class Recuperador(Protocol):
    def recuperar(self, consulta: str, top_k: int) -> list[Fragmento]: ...


class RecuperadorVacio:
    """Sin catálogo todavía: no devuelve fragmentos."""

    def recuperar(self, consulta: str, top_k: int) -> list[Fragmento]:
        return []
