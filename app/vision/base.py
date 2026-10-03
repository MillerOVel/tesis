"""Interfaces y datos del componente de visión."""

from dataclasses import dataclass, field
from typing import Protocol


@dataclass(frozen=True)
class UsoModelo:
    """Consumo de una llamada al modelo multimodal (para el costo, D1.5)."""

    tokens_entrada: int = 0
    tokens_salida: int = 0  # incluye razonamiento
    tokens_razonamiento: int = 0

    def __add__(self, otro: "UsoModelo") -> "UsoModelo":
        return UsoModelo(
            self.tokens_entrada + otro.tokens_entrada,
            self.tokens_salida + otro.tokens_salida,
            self.tokens_razonamiento + otro.tokens_razonamiento,
        )


@dataclass(frozen=True)
class DescripcionImagen:
    """Lo que el modelo multimodal ve en la foto del cliente."""

    categoria: str
    colores: list[str]
    descripcion: str
    es_moda: bool = True
    atributos: dict[str, str] = field(default_factory=dict)
    uso: UsoModelo = UsoModelo()

    def como_texto(self) -> str:
        """Texto para buscar con E5 y para entregar al modelo que responde."""
        partes = [self.descripcion.strip()]
        if self.categoria:
            partes.append(f"Categoría: {self.categoria}")
        if self.colores:
            partes.append("Colores: " + ", ".join(self.colores))
        if self.atributos:
            partes.append("; ".join(f"{k}: {v}" for k, v in self.atributos.items() if v))
        return ". ".join(p for p in partes if p)


@dataclass(frozen=True)
class PropuestaProducto:
    """Datos de producto propuestos a partir de una foto; el dueño los corrige."""

    nombre: str
    categoria: str
    descripcion: str
    colores: list[str]
    talla: str | None
    atributos: dict[str, str]
    uso: UsoModelo = UsoModelo()


class CodificadorImagen(Protocol):
    """Convierte imágenes en embeddings normalizados (norma 1)."""

    nombre: str

    def codificar(self, imagenes: list[bytes]) -> list[list[float]]: ...

    def precargar(self) -> None: ...


class AnalizadorImagen(Protocol):
    def describir(self, imagen: bytes, tipo_mime: str) -> DescripcionImagen: ...

    def proponer_producto(self, imagen: bytes, tipo_mime: str) -> PropuestaProducto: ...
