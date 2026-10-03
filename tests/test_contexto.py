from decimal import Decimal

from app.datos.modelos import Negocio, Politica, Producto, Variante
from app.motor.contexto import SIN_POLITICAS, SIN_PRODUCTOS, construir_instrucciones, ficha_producto


def _producto(**kw):
    p = Producto(id=7, nombre="Polo", precio=Decimal("39.9"), categoria="polos", atributos={}, **kw)
    return p


def test_ficha_con_variantes_agotadas_y_precio_propio():
    p = _producto(descripcion="De algodón")
    p.atributos = {"material": "algodón"}
    p.variantes = [
        Variante(talla="M", color="negro", stock=2),
        Variante(talla="L", color="", stock=0),
        Variante(talla="", color="rojo", stock=1, precio=Decimal("45")),
    ]
    ficha = ficha_producto(p)
    assert ficha.splitlines()[0] == "[P7] Polo — Precio: S/ 39.90"
    assert "  Atributos: material: algodón" in ficha
    assert "    - talla M, color negro: 2 en stock" in ficha
    assert "    - talla L: agotado" in ficha
    assert "    - color rojo: 1 en stock (S/ 45.00)" in ficha


def test_ficha_sin_variantes():
    assert "no registradas" in ficha_producto(_producto(descripcion=""))


def test_instrucciones_sin_productos_ni_politicas_lo_dicen():
    texto = construir_instrucciones(
        "$negocio|$tono|$productos|$politicas", Negocio(nombre="X", tono=""), [], [], "amable"
    )
    assert texto == f"X|amable|{SIN_PRODUCTOS}|{SIN_POLITICAS}"


def test_instrucciones_con_politicas():
    texto = construir_instrucciones(
        "$politicas",
        Negocio(nombre="X", tono="t"),
        [],
        [Politica(tipo="horario", texto="9 a 6")],
        "",
    )
    assert texto == "- Horario de atención: 9 a 6"
