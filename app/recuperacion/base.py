"""Interfaces del componente de recuperación."""

from dataclasses import dataclass
from typing import Literal, Protocol

from sqlalchemy.orm import Session

TipoFragmento = Literal["producto", "politica", "imagen"]


@dataclass(frozen=True)
class Recuperado:
    """Referencia a un producto o política recuperado y su similitud con la consulta."""

    tipo: TipoFragmento
    ref_id: int
    puntaje: float


class CodificadorTexto(Protocol):
    """Convierte textos en embeddings normalizados (norma 1)."""

    nombre: str

    def precargar(self) -> None: ...

    def codificar_consultas(self, textos: list[str]) -> list[list[float]]: ...

    def codificar_pasajes(self, textos: list[str]) -> list[list[float]]: ...


class Recuperador(Protocol):
    nombre_modelo: str

    def recuperar(
        self,
        sesion: Session,
        negocio_id: int,
        consulta: str,
        tipo: TipoFragmento,
        top_k: int,
        umbral: float,
    ) -> list[Recuperado]: ...

    def recuperar_por_imagen(
        self,
        sesion: Session,
        negocio_id: int,
        vector: list[float],
        modelo: str,
        top_k: int,
        umbral: float,
    ) -> list[Recuperado]:
        """Productos cuyas fotos se parecen más a una imagen ya representada (p. ej. con CLIP)."""
        ...
