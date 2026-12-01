import re
from decimal import Decimal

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
    # El cliente ve la respuesta, pero no las métricas (tiempo, tokens, costo).
    assert "¡Hola! ¿En qué te puedo ayudar?" in r.text and "S/" not in r.text
    conversacion_id = re.search(r'value="([0-9a-f-]{36})"', r.text).group(1)

    # La vista previa del panel (metricas=1) sí las muestra.
    assert 'name="metricas" value="1"' in cliente.get("/chat/tienda-prueba?metricas=1").text
    r = cliente.post(
        "/chat/tienda-prueba",
        data={"texto": "gracias", "conversacion_id": conversacion_id, "metricas": "1"},
    )
    assert "S/" in r.text and "tokens" in r.text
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

    assert "Casaca jean" in cliente.get("/panel/moda-demo/productos").text
    pagina = cliente.get("/panel/moda-demo/negocio").text
    assert "Delivery en Lima" in pagina and "alegre, tutea" in pagina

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
        data={"texto": "¿tienen algo así?", "metricas": "1"},
        files={"imagen": ("foto.png", FOTO, "image/png")},
    )
    assert r.status_code == 200 and "visión fusion" in r.text
    from app.datos.modelos import Mensaje

    with sesiones() as s:
        reg = s.scalars(select(RegistroRespuesta)).one()
        assert reg.tiene_imagen and reg.estrategia_vision == "fusion"
        ruta = s.scalar(select(Mensaje.imagen_ruta).where(Mensaje.id == reg.mensaje_cliente_id))
    # La foto del cliente se guarda en la carpeta de medios (nunca en el repositorio).
    assert ruta.startswith("consultas/") and cliente.get(f"/medios/{ruta}").content == FOTO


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


# Secciones del panel para la prueba de usabilidad -----------------------------------------
def test_panel_inicio_con_pasos_e_indicadores(panel, sesiones, tienda):
    pagina = panel.get("/panel/tienda-prueba").text
    # La tienda de prueba tiene productos sin foto, envío, sin horario y con tono.
    assert "Prepara tu asistente" in pagina and "3 de 6 listos" in pagina
    assert "Sube una foto de cada producto (faltan 3)" in pagina
    assert 'href="/panel/tienda-prueba/negocio#pol-horario"' in pagina
    assert 'aria-current="page">' in pagina and "Variantes agotadas" in pagina
    assert "Todavía no hay conversaciones" in pagina
    panel.post("/panel/tienda-prueba/politicas", data={"envio": "x", "horario": "9 a 6"})
    assert "4 de 6 listos" in panel.get("/panel/tienda-prueba").text

    # Una conversación de un cliente aparece en el gráfico y en las últimas consultas.
    panel.post("/chat/tienda-prueba", data={"texto": "¿tienen jeans?"})
    pagina = panel.get("/panel/tienda-prueba").text
    assert "Todavía no hay conversaciones" not in pagina and "¿tienen jeans?" in pagina
    assert "1 conversación" in pagina


def test_panel_catalogo(panel):
    pagina = panel.get("/panel/tienda-prueba/productos").text
    assert 'id="buscar"' in pagina and 'data-filtro="agotados"' in pagina
    assert 'data-filtro="jeans"' in pagina and 'data-categoria="jeans"' in pagina
    assert 'data-buscar="Jean skinny tiro alto jeans"' in pagina
    # Jean: 2 + 1 en stock; vestido: 4.
    assert "3 en stock" in pagina and "4 en stock" in pagina and "Quedan pocas" not in pagina
    assert 'aria-current="page">' in pagina


def test_panel_stock_rapido(panel, sesiones):
    from app.datos.modelos import Variante

    pagina = panel.get("/panel/tienda-prueba/stock").text
    assert "Guardar stock" in pagina and 'hx-post="/panel/tienda-prueba/stock"' in pagina
    with sesiones() as s:
        ids = s.scalars(select(Variante.id).order_by(Variante.id)).all()
    datos = {f"stock-{ids[0]}": "10", f"stock-{ids[1]}": " 0 ", "stock-99999": "7"}
    r = panel.post("/panel/tienda-prueba/stock", data=datos, follow_redirects=False)
    assert r.status_code == 303 and r.headers["location"].endswith("/stock?guardado=stock")
    with sesiones() as s:
        stocks = {v.id: v.stock for v in s.scalars(select(Variante))}
    assert stocks[ids[0]] == 10 and stocks[ids[1]] == 0 and stocks[ids[2]] == 5
    assert "Stock actualizado" in panel.get("/panel/tienda-prueba/stock?guardado=stock").text

    r = panel.post("/panel/tienda-prueba/stock", data={f"stock-{ids[0]}": "-1"})
    assert r.status_code == 422 and "Polo básico cuello redondo (M · negro)" in r.text
    assert 'value="-1"' in r.text
    with sesiones() as s:
        assert s.get(Variante, ids[0]).stock == 10


def test_panel_guarda_con_htmx_sin_recargar(panel, sesiones):
    import json

    from app.datos.modelos import Variante

    htmx = {"HX-Request": "true"}
    with sesiones() as s:
        variante = s.scalars(select(Variante.id).order_by(Variante.id)).first()
    r = panel.post("/panel/tienda-prueba/stock", data={f"stock-{variante}": "7"}, headers=htmx)
    assert r.status_code == 200 and r.headers["HX-Reswap"] == "none"
    eventos = json.loads(r.headers["HX-Trigger"])
    assert eventos["aviso"]["tipo"] == "ok" and eventos["stock-guardado"] is True

    r = panel.post("/panel/tienda-prueba/stock", data={f"stock-{variante}": "x"}, headers=htmx)
    assert json.loads(r.headers["HX-Trigger"])["aviso"]["tipo"] == "error"

    r = panel.post("/panel/tienda-prueba/tono", data={"tono": "formal"}, headers=htmx)
    assert "Tono guardado" in json.loads(r.headers["HX-Trigger"])["aviso"]["texto"]
    r = panel.post("/panel/tienda-prueba/nombre", data={"nombre": " "}, headers=htmx)
    assert json.loads(r.headers["HX-Trigger"])["aviso"]["texto"] == "Falta el nombre del negocio."
    with sesiones() as s:
        assert s.get(Variante, variante).stock == 7 and s.scalar(select(Negocio.tono)) == "formal"


def test_panel_stock_de_otro_negocio_no_cambia(panel, sesiones, catalogo):
    from app.catalogo.servicio import DatosProducto, DatosVariante
    from app.datos.modelos import Variante

    with sesiones() as s:
        otro = catalogo.crear_negocio(s, "Otra Tienda")
        producto = catalogo.guardar_producto(
            s, otro, DatosProducto("Gorra", Decimal("10"), variantes=[DatosVariante("U", "", 3)])
        )
        s.commit()
        ajena = producto.variantes[0].id
    panel.post("/panel/tienda-prueba/stock", data={f"stock-{ajena}": "0"})
    with sesiones() as s:
        assert s.get(Variante, ajena).stock == 3


def test_panel_cambiar_nombre(panel, sesiones):
    r = panel.post("/panel/tienda-prueba/nombre", data={"nombre": "Tienda Nueva"})
    assert 'data-aviso="Nombre actualizado"' in r.text and 'value="Tienda Nueva"' in r.text
    r = panel.post("/panel/tienda-prueba/nombre", data={"nombre": " "})
    assert "Escribe el nombre del negocio" in r.text
    with sesiones() as s:
        negocio = s.scalar(select(Negocio))
        # El slug (dirección del chat) no cambia.
        assert negocio.nombre == "Tienda Nueva" and negocio.slug == "tienda-prueba"


def test_panel_probar_asistente(panel):
    pagina = panel.get("/panel/tienda-prueba/probar").text
    assert '<iframe src="/chat/tienda-prueba?metricas=1"' in pagina
    assert 'value="http://testserver/chat/tienda-prueba"' in pagina


def test_archivos_estaticos_con_version(panel):
    pagina = panel.get("/panel/tienda-prueba").text
    css = re.search(r'href="(/static/css/vende\.css\?v=[0-9a-f]{10})"', pagina).group(1)
    r = panel.get(css)
    assert r.status_code == 200 and "--primario" in r.text
    assert panel.get("/static/js/panel.js").status_code == 200


def test_formato_del_chat():
    from app.canales.web.rutas import formato_chat, iniciales

    html = formato_chat("Tenemos:\n* **Polo** <b>negro</b>\n- Jean & más")
    assert str(html) == (
        "Tenemos:<br>• <strong>Polo</strong> &lt;b&gt;negro&lt;/b&gt;<br>• Jean &amp; más"
    )
    assert iniciales("Moda Demo") == "MD" and iniciales("  zapatería  ") == "Z"
    assert iniciales("¡Ofertas! Lima Centro") == "LC"
