"""Prueba con el modelo E5 real. Requiere `uv sync --group embeddings` y acceso a Hugging Face.

Se ejecuta solo con VENDE_PROBAR_E5=1 (la CI no descarga el modelo).
"""

import math
import os

import pytest

from app.recuperacion.codificadores import CodificadorE5

pytestmark = pytest.mark.skipif(
    os.environ.get("VENDE_PROBAR_E5") != "1", reason="definir VENDE_PROBAR_E5=1 para usar E5 real"
)


@pytest.fixture(scope="module")
def e5():
    return CodificadorE5(os.environ.get("VENDE_MODELO_E5", "intfloat/multilingual-e5-base"))


def _coseno(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def test_vectores_normalizados(e5):
    (v,) = e5.codificar_consultas(["hola"])
    assert math.isclose(sum(x * x for x in v), 1.0, rel_tol=1e-4)


def test_similitud_semantica_en_espanol(e5):
    (consulta,) = e5.codificar_consultas(["zapatillas para correr"])
    deporte, fiesta = e5.codificar_pasajes(
        ["Calzado deportivo para running, suela con amortiguación", "Vestido largo de fiesta"]
    )
    assert _coseno(consulta, deporte) > _coseno(consulta, fiesta)
