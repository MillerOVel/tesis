"""Codificadores de imagen: CLIP (real) y uno determinista para pruebas."""

import io
import math

NOMBRE_FALSO = "falso"


class CodificadorClip:
    """CLIP vía sentence-transformers. Compara la foto del cliente con las del catálogo."""

    def __init__(self, nombre: str, dispositivo: str = "cpu") -> None:
        self.nombre = nombre
        self._dispositivo = dispositivo
        self._modelo = None

    def precargar(self) -> None:
        self._cargar()

    def _cargar(self):
        if self._modelo is None:
            try:
                from sentence_transformers import SentenceTransformer
            except ImportError as exc:  # pragma: no cover - depende de la instalación
                raise RuntimeError(
                    "Falta sentence-transformers: instalar con `uv sync --group embeddings`"
                ) from exc
            self._modelo = SentenceTransformer(self.nombre, device=self._dispositivo)
        return self._modelo

    def codificar(self, imagenes: list[bytes]) -> list[list[float]]:
        from PIL import Image

        modelo = self._cargar()
        abiertas = [Image.open(io.BytesIO(b)).convert("RGB") for b in imagenes]
        vectores = modelo.encode(abiertas, normalize_embeddings=True)
        return [list(map(float, v)) for v in vectores]


class CodificadorImagenFalso:
    """Histograma de bytes normalizado: determinista y sin dependencias. Archivos con
    contenido parecido quedan cerca; solo sirve para las pruebas automatizadas."""

    nombre = NOMBRE_FALSO

    def precargar(self) -> None:
        pass

    def codificar(self, imagenes: list[bytes]) -> list[list[float]]:
        vectores = []
        for contenido in imagenes:
            v = [0.0] * 64
            for byte in contenido[16:]:  # sin la cabecera del formato
                v[byte % 64] += 1.0
            norma = math.sqrt(sum(x * x for x in v)) or 1.0
            vectores.append([x / norma for x in v])
        return vectores


def crear_codificador_imagen(nombre: str):
    return CodificadorImagenFalso() if nombre == NOMBRE_FALSO else CodificadorClip(nombre)
