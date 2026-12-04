import csv

import yaml

from app.catalogo.carga import cargar_catalogo
from scripts import plantilla_a_yaml as pl

ENCABEZADO_CATALOGO = ("negocio", "clave", "nombre", "categoria", "precio", "descripcion",
                       "atributos", "talla", "color", "stock", "precio_variante",
                       "n_fotos")  # fmt: skip
ENCABEZADO_POLITICAS = ("negocio", "nombre_ficticio", "fecha_corte_catalogo", "tono", "envio",
                        "horario", "pago", "cambios", "otras")  # fmt: skip


def hoja(encabezado, *filas):
    return [("Título",), ("Instrucciones",), (), encabezado, *filas]


CATALOGO = hoja(
    ENCABEZADO_CATALOGO,
    ("n0", "polo", "Polo de ejemplo", "polos", 35, "", "", "S", "negro", 6, None, 1),
    ("n1", "short", "Short falda Catania", "shorts", 27, "Tiro alto.",
     "material: Catania; detalle: botones", "M", "beige", 8, None, 3),
    ("n1", "short", "Short falda Catania", "shorts", 27, "Tiro alto.",
     "material: Catania; detalle: botones", "L", "negro", 0, 29.5, None),
    ("N2", "peluche", "Peluche Peppa", "peluches", "60", "", "", "única", "surtido", 5, None, 3),
    (None, None, None, None, None, None, None, None, None, None, None, None),
)  # fmt: skip
POLITICAS = hoja(
    ENCABEZADO_POLITICAS,
    ("n0", "Tienda N0", "", "Cercano", "Lima 24 h", "", "", "", None),
    ("n1", "Tienda N1", "07/11/2026", "Trata de usted", "Shalom", "L-S 9:00-20:00", "Yape",
     "3 días", "Mayorista desde 3 unidades"),
    ("n6", None, None, None, None, None, None, None, None),
)  # fmt: skip


def convertir():
    return pl.catalogos(pl.registros(CATALOGO), pl.registros(POLITICAS))


def test_ignora_ejemplo_y_filas_vacias_y_agrupa_variantes():
    resultado = convertir()
    assert sorted(resultado) == ["n1", "n2"]
    (short,) = resultado["n1"]["productos"]
    assert short["nombre"] == "Short falda Catania"
    assert short["precio"] == 27
    assert short["atributos"] == {"material": "Catania", "detalle": "botones"}
    assert short["variantes"] == [["M", "beige", 8], ["L", "negro", 0, 29.5]]
    assert resultado["n2"]["productos"][0]["precio"] == 60


def test_politicas_tono_y_nombre():
    n1 = convertir()["n1"]
    assert n1["negocio"] == {"nombre": "Tienda N1", "slug": "n1", "tono": "Trata de usted"}
    assert n1["politicas"] == {
        "envio": "Shalom", "horario": "L-S 9:00-20:00", "pago": "Yape",
        "cambios": "3 días", "otro": "Mayorista desde 3 unidades",
    }  # fmt: skip
    # Sin fila de políticas: nombre por defecto y sin políticas.
    assert convertir()["n2"]["negocio"]["nombre"] == "Tienda N2"
    assert convertir()["n2"]["politicas"] == {}


def test_productos_fuera_del_catalogo(tmp_path):
    ruta = tmp_path / "corpus.csv"
    with ruta.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, ["negocio", "productos_esperados"])
        w.writeheader()
        w.writerow({"negocio": "n1", "productos_esperados": "short falda CATANIA"})
        w.writerow({"negocio": "n1", "productos_esperados": "Blazer;Short falda Catania"})
        w.writerow({"negocio": "n2", "productos_esperados": ""})
    assert pl.productos_fuera_del_catalogo(ruta, convertir()) == {"n1": {"Blazer"}}


def test_el_yaml_se_carga_en_el_pmv(tmp_path, sesiones, catalogo):
    ruta = tmp_path / "catalogo.yaml"
    ruta.write_text(yaml.safe_dump(convertir()["n1"], allow_unicode=True), encoding="utf-8")
    with sesiones() as sesion:
        negocio = cargar_catalogo(sesion, catalogo, ruta)
        assert negocio.slug == "n1"
        assert [p.nombre for p in negocio.productos] == ["Short falda Catania"]
        assert len(negocio.productos[0].variantes) == 2
        tipos = {p.tipo for p in negocio.politicas}
        assert tipos == {"envio", "horario", "pago", "cambios", "otro"}
