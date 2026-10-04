"""Componente de visión de la conversación: analiza la foto del cliente según la estrategia."""

from dataclasses import dataclass, field

from app.config import ConfigVision
from app.vision.base import AnalizadorImagen, CodificadorImagen, DescripcionImagen, UsoModelo


@dataclass
class AnalisisFoto:
    """Resultado de la etapa "imagen": descripción (rutas descripcion/fusion) y embedding CLIP
    (rutas clip/fusion). Si un análisis falla, el error se registra y se sigue con el resto."""

    descripcion: DescripcionImagen | None = None
    vector: list[float] | None = None
    errores: list[str] = field(default_factory=list)

    @property
    def uso(self) -> UsoModelo:
        return self.descripcion.uso if self.descripcion else UsoModelo()


class ComponenteVision:
    def __init__(
        self,
        config: ConfigVision,
        analizador: AnalizadorImagen,
        codificador_imagen: CodificadorImagen,
    ) -> None:
        self.config = config
        self.analizador = analizador
        self.codificador_imagen = codificador_imagen

    @property
    def usa_descripcion(self) -> bool:
        return self.config.estrategia in ("descripcion", "fusion")

    @property
    def usa_clip(self) -> bool:
        return self.config.estrategia in ("clip", "fusion")

    def analizar(self, imagen: bytes, tipo_mime: str) -> AnalisisFoto:
        analisis = AnalisisFoto()
        if self.usa_descripcion:
            try:
                analisis.descripcion = self.analizador.describir(imagen, tipo_mime)
            except Exception as exc:  # el error queda en el registro de la respuesta
                analisis.errores.append(f"descripcion: {type(exc).__name__}: {exc}")
        if self.usa_clip:
            try:
                analisis.vector = self.codificador_imagen.codificar([imagen])[0]
            except Exception as exc:
                analisis.errores.append(f"clip: {type(exc).__name__}: {exc}")
        return analisis
