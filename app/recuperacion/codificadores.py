"""Codificadores de texto: multilingual-E5 (real) y uno determinista para pruebas."""

import hashlib
import math
import re
import unicodedata

NOMBRE_FALSO = "falso"


def _normalizar(v: list[float]) -> list[float]:
    norma = math.sqrt(sum(x * x for x in v))
    return [x / norma for x in v] if norma else v


class CodificadorE5:
    """multilingual-E5 vía sentence-transformers. El modelo se carga en el primer uso.

    E5 exige los prefijos "query: " para consultas y "passage: " para documentos.
    """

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

    def _codificar(self, textos: list[str]) -> list[list[float]]:
        vectores = self._cargar().encode(textos, normalize_embeddings=True)
        return [list(map(float, v)) for v in vectores]

    def codificar_consultas(self, textos: list[str]) -> list[list[float]]:
        return self._codificar([f"query: {t}" for t in textos])

    def codificar_pasajes(self, textos: list[str]) -> list[list[float]]:
        return self._codificar([f"passage: {t}" for t in textos])


class CodificadorFalso:
    """Bolsa de palabras con hashing: determinista, sin red y con similitud útil para pruebas
    (textos que comparten palabras quedan cerca)."""

    nombre = NOMBRE_FALSO

    def __init__(self, dimension: int = 256) -> None:
        self.dimension = dimension

    def precargar(self) -> None:
        pass

    def _vector(self, texto: str) -> list[float]:
        sin_tildes = unicodedata.normalize("NFKD", texto.lower()).encode("ascii", "ignore")
        v = [0.0] * self.dimension
        for palabra in re.findall(r"[a-z0-9]+", sin_tildes.decode()):
            h = int.from_bytes(hashlib.sha256(palabra.encode()).digest()[:4], "big")
            v[h % self.dimension] += 1.0
        return _normalizar(v)

    def codificar_consultas(self, textos: list[str]) -> list[list[float]]:
        return [self._vector(t) for t in textos]

    def codificar_pasajes(self, textos: list[str]) -> list[list[float]]:
        return [self._vector(t) for t in textos]


def crear_codificador(nombre: str):
    return CodificadorFalso() if nombre == NOMBRE_FALSO else CodificadorE5(nombre)
