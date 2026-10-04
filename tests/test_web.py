import re

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import func, select

from app.cuentas import servicio as cuentas
from app.datos.modelos import Negocio, Producto, RegistroRespuesta
from app.main import crear_app
from app.motor.falso import ProveedorFalso

PNG = b"\x89PNG\r\n\x1a\n" + b"\0" * 20


CLAVE = "clave-de-prueba"


@pytest.fixture
def cliente(config, sesiones, codificador, tmp_path):
    app = crear_app(config, ProveedorFalso(), sesiones, codificador, tmp_path / "medios")
    return TestClient(app)


def token_csrf(html: str) -> str:
    return re.search(r'name="csrf" value="([^"]+)"', html).group(1)


def ingresar(cliente, usuario: str, clave: str = CLAVE) -> None:
    """Abre la sesión y deja el token CSRF en las cabeceras del cliente."""
    r = cliente.post("/panel/ingresar", data={"usuario": usuario, "clave": clave})
    assert r.status_code == 200, r.text
    cliente.headers["X-CSRF-Token"] = token_csrf(r.text)


@pytest.fixture
def panel(cliente, sesiones, tienda):
    """Cliente con la sesión del dueño de la tienda de prueba abierta."""
    with sesiones() as s:
        cuentas.crear_usuario(s, s.get(Negocio, tienda), "tienda", CLAVE)
        s.commit()
    ingresar(cliente, "tienda")
    return cliente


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
    datos = {"nombre": "Moda Demo", "usuario": " Duena@Correo.pe ", "clave": CLAVE,
             "confirmacion": CLAVE}  # fmt: skip
    r = cliente.post("/panel/registro", data=datos, follow_redirects=False)
    assert r.status_code == 303 and r.headers["location"] == "/panel/moda-demo"
    pagina = cliente.get("/panel").text
    assert "Moda Demo" in pagina
    cliente.headers["X-CSRF-Token"] = token_csrf(pagina)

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


def test_panel_muestra_errores_de_validacion(cliente, panel):
    r = cliente.post(
        "/panel/tienda-prueba/productos",
        data={"nombre": "Gorra", "precio": "barato", "talla": [""], "color": [""],
              "stock": [""], "precio_variante": [""]},
    )  # fmt: skip
    assert r.status_code == 422
    assert "no es un número" in r.text and 'value="Gorra"' in r.text

    r = cliente.post("/panel/registro", data={"nombre": "", "usuario": "otra", "clave": CLAVE,
                                              "confirmacion": CLAVE})  # fmt: skip
    assert r.status_code == 422 and "Falta el nombre" in r.text


def test_panel_rechaza_archivo_que_no_es_imagen(cliente, sesiones, panel):
    with sesiones() as s:
        producto_id = s.scalar(select(Producto.id))
    r = cliente.post(
        f"/panel/tienda-prueba/productos/{producto_id}/imagenes",
        files={"archivos": ("x.txt", b"hola", "image/png")},
    )
    assert r.status_code == 422 and "JPG, PNG o WEBP" in r.text


def test_panel_404(cliente, panel):
    assert cliente.get("/panel/no-existe").status_code == 404
    assert cliente.get("/panel/tienda-prueba/productos/999").status_code == 404


# Visión en el chat y en el panel ----------------------------------------------------------
FOTO = PNG + b"\x01" * 100


def test_chat_con_foto(cliente, sesiones, tienda):
    r = cliente.post(
        "/chat/tienda-prueba",
        data={"texto": "¿tienen algo así?"},
        files={"imagen": ("foto.png", FOTO, "image/png")},
    )
    assert r.status_code == 200
    assert '<img src="/medios/consultas/' in r.text and "visión fusion" in r.text
    ruta = re.search(r'src="/medios/(consultas/[^"]+)"', r.text).group(1)
    assert cliente.get(f"/medios/{ruta}").content == FOTO
    with sesiones() as s:
        reg = s.scalars(select(RegistroRespuesta)).one()
        assert reg.tiene_imagen and reg.estrategia_vision == "fusion"


def test_chat_solo_foto_sin_texto(cliente, tienda):
    r = cliente.post("/chat/tienda-prueba", files={"imagen": ("f.png", FOTO, "image/png")})
    assert r.status_code == 200 and "¡Hola!" in r.text


def test_chat_foto_invalida_muestra_aviso(cliente, tienda):
    r = cliente.post(
        "/chat/tienda-prueba", data={"texto": "x"}, files={"imagen": ("f.gif", b"GIF89a", "x")}
    )
    assert r.status_code == 200 and "JPG, PNG o WEBP" in r.text


def test_chat_sin_texto_ni_foto(cliente, tienda):
    assert cliente.post("/chat/tienda-prueba", data={"texto": "  "}).status_code == 422


def test_panel_producto_desde_foto(cliente, sesiones, panel):
    assert "Analizar foto" in cliente.get("/panel/tienda-prueba/productos/desde-foto").text
    r = cliente.post(
        "/panel/tienda-prueba/productos/desde-foto",
        files={"archivo": ("p.png", FOTO, "image/png")},
    )
    assert r.status_code == 200
    # Propuesta del proveedor falso: polo negro.
    assert 'value="Polo negro básico"' in r.text and 'value="negro"' in r.text
    assert "manga: corta" in r.text and "La IA propuso" in r.text
    pendiente = re.search(r'name="imagen_pendiente" value="([^"]+)"', r.text).group(1)

    # Sin precio: error de validación, la foto pendiente se conserva.
    datos = {"nombre": "Polo negro básico", "precio": "", "talla": ["M"], "color": ["negro"],
             "stock": ["3"], "precio_variante": [""], "imagen_pendiente": pendiente}  # fmt: skip
    r = cliente.post("/panel/tienda-prueba/productos", data=datos)
    assert r.status_code == 422 and f'value="{pendiente}"' in r.text

    datos["precio"] = "39.90"
    r = cliente.post("/panel/tienda-prueba/productos", data=datos, follow_redirects=False)
    assert r.status_code == 303
    with sesiones() as s:
        from app.datos.modelos import Producto

        producto = s.scalar(select(Producto).where(Producto.nombre == "Polo negro básico"))
        assert len(producto.imagenes) == 1
        assert cliente.get(f"/medios/{producto.imagenes[0].ruta}").content == FOTO


def test_panel_rechaza_foto_pendiente_manipulada(cliente, panel):
    r = cliente.post(
        "/panel/tienda-prueba/productos",
        data={"nombre": "X", "precio": "10", "imagen_pendiente": "../../config/modelos.yaml"},
    )
    assert r.status_code == 422 and "no es válida" in r.text


def test_precarga_los_modelos_al_arrancar(config, sesiones, tmp_path):
    from app.recuperacion.codificadores import CodificadorFalso
    from app.vision.codificadores import CodificadorImagenFalso

    cargados = []

    class Texto(CodificadorFalso):
        def precargar(self):
            cargados.append("texto")

    class Imagen(CodificadorImagenFalso):
        def precargar(self):
            cargados.append("imagen")

    app = crear_app(config, ProveedorFalso(), sesiones, Texto(), tmp_path, Imagen())
    assert cargados == []
    with TestClient(app):
        assert cargados == ["texto", "imagen"]
