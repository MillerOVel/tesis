import re

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import func, select

from app.datos.modelos import Negocio, Producto, RegistroRespuesta
from app.main import crear_app
from app.motor.falso import ProveedorFalso

PNG = b"\x89PNG\r\n\x1a\n" + b"\0" * 20


@pytest.fixture
def cliente(config, sesiones, codificador, tmp_path):
    app = crear_app(config, ProveedorFalso(), sesiones, codificador, tmp_path / "medios")
    return TestClient(app)


def test_chat_web_del_negocio(cliente, sesiones, tienda):
    pagina = cliente.get("/chat/tienda-prueba")
    assert pagina.status_code == 200 and "Tienda Prueba" in pagina.text

    r = cliente.post("/chat/tienda-prueba", data={"texto": "hola"})
    assert r.status_code == 200
    assert "¡Hola! ¿En qué te puedo ayudar?" in r.text and "S/" in r.text
    conversacion_id = re.search(r'value="([0-9a-f-]{36})"', r.text).group(1)

    cliente.post(
        "/chat/tienda-prueba", data={"texto": "gracias", "conversacion_id": conversacion_id}
    )
    with sesiones() as s:
        assert s.scalar(select(func.count()).select_from(RegistroRespuesta)) == 2
        assert set(s.scalars(select(RegistroRespuesta.conversacion_id))) == {conversacion_id}


def test_chat_de_negocio_inexistente(cliente):
    assert cliente.get("/chat/no-existe").status_code == 404
    assert cliente.post("/chat/no-existe", data={"texto": "hola"}).status_code == 404


def test_rechaza_mensaje_vacio(cliente, tienda):
    assert cliente.post("/chat/tienda-prueba", data={"texto": ""}).status_code == 422


def test_inicio_redirige_al_panel(cliente):
    r = cliente.get("/", follow_redirects=False)
    assert r.status_code == 307 and r.headers["location"] == "/panel"


def test_salud_expone_huella(cliente, config):
    assert cliente.get("/salud").json()["huella_config"] == config.huella


# Panel ------------------------------------------------------------------------------------
def test_panel_flujo_completo(cliente, sesiones):
    r = cliente.post("/panel/negocios", data={"nombre": "Moda Demo"}, follow_redirects=False)
    assert r.status_code == 303 and r.headers["location"] == "/panel/moda-demo"
    assert "Moda Demo" in cliente.get("/panel").text

    cliente.post("/panel/moda-demo/tono", data={"tono": "alegre, tutea"})
    cliente.post(
        "/panel/moda-demo/politicas",
        data={"envio": "Delivery en Lima S/ 10", "horario": "9 a 6", "pago": ""},
    )
    r = cliente.post(
        "/panel/moda-demo/productos",
        data={
            "nombre": "Casaca jean",
            "precio": "120",
            "categoria": "casacas",
            "descripcion": "Casaca de jean clásica",
            "atributos": "material: denim",
            "talla": ["M", "L", ""],
            "color": ["azul", "azul", ""],
            "stock": ["2", "0", ""],
            "precio_variante": ["", "130", ""],
        },
        follow_redirects=False,
    )
    assert r.status_code == 303
    url_producto = r.headers["location"].split("?")[0]

    pagina = cliente.get("/panel/moda-demo").text
    assert "Casaca jean" in pagina and "Delivery en Lima" in pagina and "alegre, tutea" in pagina

    with sesiones() as s:
        negocio = s.scalar(select(Negocio).where(Negocio.slug == "moda-demo"))
        producto = negocio.productos[0]
        assert [(v.talla, v.stock, v.precio) for v in producto.variantes] == [
            ("M", 2, None),
            ("L", 0, 130),
        ]
        assert producto.atributos == {"material": "denim"}
        assert {p.tipo for p in negocio.politicas} == {"envio", "horario"}

    # Editar: el formulario muestra los datos y guarda los cambios.
    assert 'value="Casaca jean"' in cliente.get(url_producto).text
    cliente.post(
        url_producto,
        data={"nombre": "Casaca jean oversize", "precio": "125", "talla": ["M"],
              "color": ["azul"], "stock": ["5"], "precio_variante": [""]},
    )  # fmt: skip

    # Fotos
    r = cliente.post(f"{url_producto}/imagenes", files={"archivos": ("f.png", PNG, "image/png")})
    assert r.status_code == 200
    with sesiones() as s:
        producto = s.scalar(select(Producto))
        assert producto.nombre == "Casaca jean oversize" and producto.variantes[0].stock == 5
        ruta = producto.imagenes[0].ruta
    assert cliente.get(f"/medios/{ruta}").content == PNG

    # Eliminar
    cliente.post(f"{url_producto}/eliminar")
    with sesiones() as s:
        assert s.scalar(select(func.count()).select_from(Producto)) == 0


def test_panel_muestra_errores_de_validacion(cliente, tienda):
    r = cliente.post(
        "/panel/tienda-prueba/productos",
        data={"nombre": "Gorra", "precio": "barato", "talla": [""], "color": [""],
              "stock": [""], "precio_variante": [""]},
    )  # fmt: skip
    assert r.status_code == 422
    assert "no es un número" in r.text and 'value="Gorra"' in r.text

    r = cliente.post("/panel/negocios", data={"nombre": ""})
    assert r.status_code == 422


def test_panel_rechaza_archivo_que_no_es_imagen(cliente, sesiones, tienda):
    with sesiones() as s:
        producto_id = s.scalar(select(Producto.id))
    r = cliente.post(
        f"/panel/tienda-prueba/productos/{producto_id}/imagenes",
        files={"archivos": ("x.txt", b"hola", "image/png")},
    )
    assert r.status_code == 422 and "JPG, PNG o WEBP" in r.text


def test_panel_404(cliente, tienda):
    assert cliente.get("/panel/no-existe").status_code == 404
    assert cliente.get("/panel/tienda-prueba/productos/999").status_code == 404
