from decimal import Decimal

import pytest

from app.catalogo.servicio import (
    ErrorValidacion,
    generar_slug,
    leer_atributos,
    leer_precio,
    leer_stock,
)
from app.datos.modelos import Negocio, Politica
from app.vision.imagenes import ImagenInvalida, tipo_imagen

PNG = b"\x89PNG\r\n\x1a\n" + b"\0" * 20
JPG = b"\xff\xd8\xff\xe0" + b"\0" * 20
WEBP = b"RIFF\0\0\0\0WEBP" + b"\0" * 20


@pytest.mark.parametrize(
    ("texto", "esperado"),
    [("39.9", Decimal("39.90")), ("S/ 45", Decimal("45.00")), ("12,5", Decimal("12.50"))],
)
def test_leer_precio(texto, esperado):
    assert leer_precio(texto) == esperado


@pytest.mark.parametrize("texto", ["", "abc", "-1"])
def test_leer_precio_invalido(texto):
    with pytest.raises(ErrorValidacion):
        leer_precio(texto)


def test_precio_opcional_vacio():
    assert leer_precio("", opcional=True) is None


def test_leer_stock():
    assert leer_stock("") == 0 and leer_stock(" 4 ") == 4
    with pytest.raises(ErrorValidacion):
        leer_stock("-2")


def test_leer_atributos():
    assert leer_atributos("material: algodón\n\n estilo : casual \nvacío:") == {
        "material": "algodón",
        "estilo": "casual",
    }
    with pytest.raises(ErrorValidacion, match="nombre: valor"):
        leer_atributos("sin dos puntos")


def test_tipo_imagen_por_firma():
    assert tipo_imagen(PNG) == ("image/png", "png")
    assert tipo_imagen(JPG) == ("image/jpeg", "jpg")
    assert tipo_imagen(WEBP) == ("image/webp", "webp")
    with pytest.raises(ImagenInvalida):
        tipo_imagen(b"GIF89a")
    with pytest.raises(ImagenInvalida, match="5 MB"):
        tipo_imagen(PNG + b"\0" * 5 * 1024 * 1024)


def test_slug_unico(sesiones, catalogo):
    assert generar_slug("Moda Ñusta & Cía.") == "moda-nusta-cia"
    with sesiones() as s:
        a = catalogo.crear_negocio(s, "Moda Lima")
        b = catalogo.crear_negocio(s, "Moda Lima")
        assert (a.slug, b.slug) == ("moda-lima", "moda-lima-2")
        with pytest.raises(ErrorValidacion):
            catalogo.crear_negocio(s, "  ")


def test_politica_crear_actualizar_y_borrar(sesiones, tienda, catalogo):
    with sesiones() as s:
        negocio = s.get(Negocio, tienda)
        catalogo.guardar_politica(s, negocio, "horario", "Lunes a sábado")
        catalogo.guardar_politica(s, negocio, "envio", "Solo Lima")
        catalogo.guardar_politica(s, negocio, "pago", "")
        s.commit()
        tipos = {p.tipo: p.texto for p in s.query(Politica).filter_by(negocio_id=tienda)}
        assert tipos == {"envio": "Solo Lima", "horario": "Lunes a sábado"}
        with pytest.raises(ErrorValidacion):
            catalogo.guardar_politica(s, negocio, "inventada", "x")


def test_imagenes_se_guardan_y_borran_del_disco(sesiones, tienda, catalogo):
    with sesiones() as s:
        negocio = s.get(Negocio, tienda)
        producto = negocio.productos[0]
        imagen = catalogo.agregar_imagen(s, negocio, producto.id, PNG)
        s.commit()
        archivo = catalogo.dir_medios / imagen.ruta
        assert archivo.read_bytes() == PNG and imagen.ruta.startswith(f"{tienda}/")
        assert catalogo.eliminar_imagen(s, negocio, imagen.id) == producto.id
        s.commit()
        assert not archivo.exists()


def test_no_accede_a_productos_de_otro_negocio(sesiones, tienda, catalogo):
    with sesiones() as s:
        producto_id = s.get(Negocio, tienda).productos[0].id
        otro = catalogo.crear_negocio(s, "Otra")
        with pytest.raises(LookupError):
            catalogo.eliminar_producto(s, otro, producto_id)
        with pytest.raises(LookupError):
            catalogo.agregar_imagen(s, otro, producto_id, PNG)
