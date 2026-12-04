from collections import Counter

from scripts.confirmacion_duenos import _estrato, muestra


def filas():
    texto = [
        {"id": f"N2-T{i:03d}", "tipo_consulta": "precio",
         "productos_esperados": "" if i <= 20 else "Peluche"}
        for i in range(1, 41)
    ]  # fmt: skip
    foto = [{"id": f"N2-I{i:03d}", "tipo_consulta": "imagen", "productos_esperados": "Peluche"}
            for i in range(1, 17)]  # fmt: skip
    return texto + foto


def test_muestra_proporcional_y_reproducible():
    elegidas = muestra(filas(), 20, "20261204-n2")
    assert len(elegidas) == 20 and len({f["id"] for f in elegidas}) == 20
    # 56 filas: 20 fuera del catálogo (7.1), 20 de texto en catálogo (7.1), 16 con foto (5.7).
    assert Counter(map(_estrato, elegidas)) == {
        ("texto", "fuera"): 7, ("texto", "catalogo"): 7, ("foto", "catalogo"): 6,
    }  # fmt: skip
    assert elegidas == muestra(filas(), 20, "20261204-n2")
    assert elegidas != muestra(filas(), 20, "otra-semilla")


def test_muestra_mayor_que_el_negocio_devuelve_todas():
    assert len(muestra(filas()[:5], 20, "s")) == 5
