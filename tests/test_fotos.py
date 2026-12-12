"""Fotos de los productos en las respuestas y catálogo web del negocio."""

import json
from decimal import Decimal

import httpx
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import select

from app.canales.telegram import bot as tg
from app.catalogo import publico
from app.datos.modelos import Mensaje, Negocio, Producto, Variante
from app.main import crear_app
from app.motor import marcas
from app.motor.falso import ProveedorFalso
from app.motor.servicio import MotorConversacional
from tests.test_telegram import TOKEN, TelegramFalso, mensaje
from tests.test_web import PNG, cliente, panel  # noqa: F401 (fixtures)


@pytest.fixture
def ids(sesiones, catalogo, tienda) -> dict[str, int]:
    """Ids de los productos de la tienda; el polo y el jean tienen foto, el vestido no."""
    with sesiones() as s:
        negocio = s.get(Negocio, tienda)
        por_nombre = {p.nombre.split()[0].lower(): p.id for p in negocio.productos}
        for nombre in ("polo", "jean"):
            catalogo.agregar_imagen(s, negocio, por_nombre[nombre], PNG + nombre.encode())
        s.commit()
    return por_nombre


def _texto(ids, cola: str) -> str:
    return "Te recomiendo el polo básico y el jean skinny.\n" + cola.format(**ids)


# Marcas -----------------------------------------------------------------------------------
def test_extrae_fotos_y_catalogo():
    texto = "Mira estos:\n<<FOTOS P12, P7 P12>>\n<<CATALOGO>>"
    limpio, m = marcas.extraer(texto)
    assert limpio == "Mira estos:" and m.fotos == (12, 7) and m.catalogo
    assert marcas.extraer("Hola") == ("Hola", marcas.Marcas())
    # Variantes de escritura y marca cortada por el límite de tokens.
    assert marcas.extraer("Sí <<foto p3>> <<Catálogo>>")[1] == marcas.Marcas((3,), True)
    assert marcas.extraer("Claro, aquí va.\n<<FOTOS P1")[0] == "Claro, aquí va."
    assert marcas.marca_fotos([4, 9]) == "<<FOTOS P4 P9>>"


def test_precio_y_disponibilidad_publicos():
    p = Producto(id=1, nombre="Polo", precio=Decimal("39.90"), categoria="polos")
    p.variantes = [
        Variante(talla="S", color="blanco", stock=5, precio=Decimal("35.00")),
        Variante(talla="M", color="negro", stock=0),
    ]
    assert publico.texto_precio(p) == "desde S/ 35.00"
    assert publico.disponibles(p, "talla") == [("S", True), ("M", False)]
    assert not publico.agotado(p)
    p.variantes[0].stock = 0
    assert publico.texto_precio(p) == "S/ 39.90" and publico.agotado(p)
    otro = Producto(id=2, nombre="Gorra", precio=Decimal("20"), categoria="")
    otro.variantes = []
    assert [c for c, _ in publico.por_categoria([otro, p])] == ["polos", "otros"]
    assert publico.enlace_catalogo("https://x.pe/", "moda", 3) == "https://x.pe/catalogo/moda#p3"
    assert publico.enlace_catalogo(None, "moda") == "/catalogo/moda"


# Motor ------------------------------------------------------------------------------------
def _motor(config, sesiones, recuperador, texto, **kw):
    proveedor = ProveedorFalso(texto)
    return MotorConversacional(config, proveedor, sesiones, recuperador, **kw), proveedor


def test_adjunta_fotos_de_productos_recuperados(config, sesiones, recuperador, ids):
    motor, proveedor = _motor(
        config, sesiones, recuperador, _texto(ids, "<<FOTOS P{polo} P{vestido} P999 P{jean}>>"),
        url_publica="https://vende.pe",
    )  # fmt: skip
    r = motor.responder(_tienda(sesiones), "¿tienen polos y jeans?", "web")
    assert "<<" not in r.texto and r.texto.endswith("jean skinny.")
    # El vestido no tiene foto y P999 no existe: solo quedan el polo y el jean, en ese orden.
    assert [p.id for p in r.productos] == [ids["polo"], ids["jean"]]
    polo = r.productos[0]
    assert polo.nombre == "Polo básico cuello redondo" and polo.precio == "desde S/ 35.00"
    assert polo.foto.startswith("/medios/")
    assert polo.enlace == f"https://vende.pe/catalogo/tienda-prueba#p{ids['polo']}"
    with sesiones() as s:
        agente = s.scalars(select(Mensaje).where(Mensaje.rol == "agente")).one()
        assert agente.productos_mostrados == [ids["polo"], ids["jean"]]

    # En el turno siguiente, el modelo ve qué fotos ya envió y, si las vuelve a marcar, no se
    # repiten.
    r = motor.responder(_tienda(sesiones), "¿y en talla L?", "web", r.conversacion_id)
    turno_agente = proveedor.llamadas[-1]["turnos"][1]
    assert turno_agente.rol == "agente"
    assert turno_agente.texto.endswith(f"<<FOTOS P{ids['polo']} P{ids['jean']}>>")
    assert r.productos == () and "<<" not in r.texto


def test_limite_y_fotos_apagadas(config, sesiones, recuperador, ids):
    cat = config.agente.catalogo
    for cambio, esperadas in (({"max_fotos": 1}, 1), ({"fotos_habilitadas": False}, 0)):
        agente = config.agente.model_copy(update={"catalogo": cat.model_copy(update=cambio)})
        cfg = config.model_copy(update={"agente": agente})
        motor, _ = _motor(cfg, sesiones, recuperador, _texto(ids, "<<FOTOS P{polo} P{jean}>>"))
        r = motor.responder(_tienda(sesiones), "polos y jeans", "web")
        assert len(r.productos) == esperadas and "<<" not in r.texto


def test_producto_de_otro_negocio_no_se_muestra(config, sesiones, recuperador, catalogo, ids):
    with sesiones() as s:
        otra = catalogo.crear_negocio(s, "Otra Tienda", "")
        s.commit()
        otra_id = otra.id
    motor, _ = _motor(config, sesiones, recuperador, _texto(ids, "<<FOTOS P{polo}>>"))
    assert motor.responder(otra_id, "polos", "web").productos == ()


def test_catalogo_agrega_el_enlace(config, sesiones, recuperador, ids):
    texto = "¡Claro! Tenemos polos, jeans y vestidos.\n<<CATALOGO>>\n<<DERIVAR consulta | x>>"
    motor, _ = _motor(config, sesiones, recuperador, texto, url_publica="https://vende.pe")
    r = motor.responder(_tienda(sesiones), "¿me pasas el catálogo?", "web")
    partes = r.texto.split("\n\n")
    assert partes[0] == "¡Claro! Tenemos polos, jeans y vestidos."
    assert partes[1] == (
        "Aquí puedes ver todo el catálogo de Tienda Prueba, con fotos y precios: "
        "https://vende.pe/catalogo/tienda-prueba"
    )
    # El mensaje de la derivación va al final.
    assert "código" in partes[2] and r.aviso is not None


def _tienda(sesiones) -> int:
    with sesiones() as s:
        return s.scalar(select(Negocio.id).where(Negocio.slug == "tienda-prueba"))


# Canales ----------------------------------------------------------------------------------
@pytest.fixture
def app_con(config, sesiones, codificador, tmp_path):
    def crear(texto: str) -> TestClient:
        return TestClient(
            crear_app(config, ProveedorFalso(texto), sesiones, codificador, tmp_path / "medios")
        )

    return crear


def test_chat_web_y_api_muestran_las_fotos(app_con, ids):
    web = app_con(_texto(ids, "<<FOTOS P{polo} P{jean}>>"))
    html = web.post("/chat/tienda-prueba", data={"texto": "polos y jeans"}).text
    assert html.count('class="productos-chat"') == 1 and html.count("<img") == 2
    assert f'href="/catalogo/tienda-prueba#p{ids["polo"]}"' in html and "&lt;&lt;" not in html

    datos = web.post("/api/tienda-prueba/mensajes", data={"texto": "polos"}).json()
    assert [p["id"] for p in datos["productos"]] == [ids["polo"], ids["jean"]]
    foto = web.get(datos["productos"][0]["foto"])
    assert foto.status_code == 200 and foto.content.startswith(PNG)


def test_telegram_envia_las_fotos_despues_del_texto(app_con, ids):
    web = app_con(_texto(ids, "<<FOTOS P{polo} P{jean}>>"))
    telegram = TelegramFalso()
    telegram.fotos = []
    telegram.enviar_fotos = lambda chat_id, fotos: telegram.fotos.append((chat_id, fotos))
    bot = tg.Bot(telegram, tg.ClienteVende("tienda-prueba", web), clave_seudonimo=TOKEN)
    bot.procesar(mensaje(text="polos y jeans"))
    assert telegram.enviados[0][1].endswith("jean skinny.")
    ((chat_id, fotos),) = telegram.fotos
    assert chat_id == 111 and [c[: len(PNG)] for c, _ in fotos] == [PNG, PNG]
    assert fotos[0][1] == "Polo básico cuello redondo · desde S/ 35.00"

    # Si las fotos fallan, el cliente ya tiene el texto: no recibe el mensaje de falla.
    def falla(chat_id, fotos):
        raise tg.ErrorTelegram("sendMediaGroup: error")

    telegram.enviar_fotos = falla
    bot.procesar(mensaje(text="polos y jeans", update_id=2))
    assert tg.MENSAJE_FALLA not in [t for _, t in telegram.enviados]


def test_leyenda_con_enlace_absoluto():
    p = {"nombre": "Polo", "precio": "S/ 30.00", "enlace": "/catalogo/x#p1"}
    assert tg.leyenda(p) == "Polo · S/ 30.00"
    p["enlace"] = "https://vende.pe/catalogo/x#p1"
    assert tg.leyenda(p) == "Polo · S/ 30.00\nhttps://vende.pe/catalogo/x#p1"


def test_api_de_telegram_envia_foto_o_album():
    pedidos = []

    def responder(request):
        pedidos.append(request)
        return httpx.Response(200, json={"ok": True, "result": {}})

    api = tg.TelegramAPI(TOKEN, httpx.Client(transport=httpx.MockTransport(responder)))
    api.enviar_fotos(1, [(PNG, "Polo · S/ 30.00")])
    api.enviar_fotos(1, [(PNG, "Polo"), (PNG, "Jean")])
    assert [p.url.path.rsplit("/", 1)[1] for p in pedidos] == ["sendPhoto", "sendMediaGroup"]
    album = pedidos[1].content.decode("latin-1")
    media = json.loads(album.split('name="media"\r\n\r\n')[1].split("\r\n--")[0])
    assert [m["media"] for m in media] == ["attach://f0", "attach://f1"]
    assert 'name="f1"' in album and "Polo · S/ 30.00".encode() in pedidos[0].content


# Catálogo web -----------------------------------------------------------------------------
def test_catalogo_web(app_con, sesiones, ids):
    web = app_con("hola")
    with sesiones() as s:
        jean = s.get(Producto, ids["jean"])
        for v in jean.variantes:
            v.stock = 0
        s.commit()
    html = web.get("/catalogo/tienda-prueba").text
    assert "Tienda Prueba" in html and "3 productos" in html
    for nombre in ("Polo básico cuello redondo", "Jean skinny tiro alto", "Vestido floral"):
        assert nombre in html
    assert "desde S/ 35.00" in html and "S/ 75.00" in html
    assert html.count("insignia-peligro") == 1  # el jean, agotado
    assert 'class="sin-stock"' in html  # talla L del polo, agotada
    assert f'id="p{ids["polo"]}"' in html and 'href="/chat/tienda-prueba"' in html
    assert "Envíos a todo Lima" in html and "Yape, Plin" in html
    assert "wa.me" not in html  # sin WhatsApp registrado no hay botón de pedido

    with sesiones() as s:
        s.scalar(select(Negocio).where(Negocio.slug == "tienda-prueba")).whatsapp = "51987654321"
        s.commit()
    html = web.get("/catalogo/tienda-prueba").text
    # Pedir por WhatsApp en el polo y el vestido (el jean está agotado) y en la cabecera.
    assert html.count('href="/ir/whatsapp/tienda-prueba?origen=') == 3
    assert web.get("/catalogo/no-existe").status_code == 404


def test_panel_enlaza_el_catalogo_y_muestra_las_fotos_enviadas(app_con, sesiones, ids, panel):  # noqa: F811
    assert 'href="/catalogo/tienda-prueba"' in panel.get("/panel/tienda-prueba/productos").text
    assert "/catalogo/tienda-prueba" in panel.get("/panel/tienda-prueba/probar").text
    web = app_con(_texto(ids, "<<FOTOS P{polo}>>"))
    conversacion = web.post("/api/tienda-prueba/mensajes", data={"texto": "polo"}).json()
    html = panel.get(f"/panel/tienda-prueba/conversaciones/{conversacion['conversacion_id']}")
    assert 'class="msg-productos"' in html.text and "Polo básico cuello redondo" in html.text
