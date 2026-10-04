import threading

import httpx
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import func, select

from app.canales.telegram import bot as tg
from app.datos.modelos import Conversacion, RegistroRespuesta
from app.main import crear_app
from app.motor.falso import ProveedorFalso
from tests.test_web import PNG

FOTO = PNG + b"\x01" * 100
TOKEN = "123456:token-secreto"


class TelegramFalso:
    """Registra lo que el bot envía; descarga siempre la misma foto."""

    def __init__(self, lotes: list[list[dict]] | None = None):
        self.enviados: list[tuple[int, str]] = []
        self.descargas: list[str] = []
        self.lotes = list(lotes or [])
        self.desde: list[int] = []

    def borrar_webhook(self):
        pass

    def actualizaciones(self, desde, espera_s=30):
        self.desde.append(desde)
        return self.lotes.pop(0) if self.lotes else []

    def enviar_mensaje(self, chat_id, texto):
        self.enviados.append((chat_id, texto))

    def escribiendo(self, chat_id):
        pass

    def descargar(self, file_id):
        self.descargas.append(file_id)
        return FOTO


@pytest.fixture
def cliente(config, sesiones, codificador, tmp_path):
    return TestClient(crear_app(config, ProveedorFalso(), sesiones, codificador, tmp_path))


@pytest.fixture
def telegram():
    return TelegramFalso()


@pytest.fixture
def bot(telegram, cliente, tienda):
    # TestClient es un httpx.Client: el bot llama a la API real con el proveedor falso.
    return tg.Bot(telegram, tg.ClienteVende("tienda-prueba", cliente), clave_seudonimo=TOKEN)


def mensaje(chat_id=111, update_id=1, tipo="private", **campos):
    return {"update_id": update_id, "message": {"chat": {"id": chat_id, "type": tipo}, **campos}}


def test_responde_texto_y_mantiene_la_conversacion(bot, telegram, sesiones):
    bot.procesar(mensaje(text="hola"))
    bot.procesar(mensaje(text="¿tienen polos?"))
    bot.procesar(mensaje(chat_id=222, text="hola"))
    assert [c for c, _ in telegram.enviados] == [111, 111, 222]
    assert telegram.enviados[0][1].startswith("¡Hola!")
    with sesiones() as s:
        assert set(s.scalars(select(RegistroRespuesta.canal))) == {"telegram"}
        conversaciones = s.scalars(select(Conversacion)).all()
        assert len(conversaciones) == 2
        # El id del chat no se guarda: solo su HMAC.
        assert all("111" not in c.ref_externa and len(c.ref_externa) == 40 for c in conversaciones)


def test_start_saluda_y_reinicia_la_conversacion(bot, telegram, sesiones):
    bot.procesar(mensaje(text="hola"))
    bot.procesar(mensaje(text="/start"))
    assert "asistente de Tienda Prueba" in telegram.enviados[-1][1]
    bot.procesar(mensaje(text="hola de nuevo"))
    with sesiones() as s:
        assert s.scalar(select(func.count()).select_from(Conversacion)) == 2
        ids = s.scalars(select(RegistroRespuesta.conversacion_id)).all()
        assert ids[0] != ids[1]


def test_foto_con_descripcion(bot, telegram, sesiones):
    fotos = [{"file_id": "chica", "file_size": 100}, {"file_id": "grande", "file_size": 900}]
    bot.procesar(mensaje(photo=fotos, caption="¿tienen algo así?"))
    assert telegram.descargas == ["grande"]
    with sesiones() as s:
        assert s.scalars(select(RegistroRespuesta)).one().tiene_imagen


def test_foto_como_documento(bot, telegram):
    bot.procesar(mensaje(document={"file_id": "doc", "mime_type": "image/png", "file_size": 9}))
    assert telegram.descargas == ["doc"] and telegram.enviados[0][1].startswith("¡Hola!")


def test_foto_muy_pesada_no_se_descarga(bot, telegram):
    bot.procesar(mensaje(photo=[{"file_id": "x", "file_size": 6 * 1024 * 1024}]))
    assert telegram.descargas == [] and telegram.enviados == [(111, tg.MENSAJE_FOTO_GRANDE)]


def test_formato_no_admitido(bot, telegram):
    bot.procesar(mensaje(sticker={"file_id": "s"}))
    bot.procesar(mensaje(document={"file_id": "d", "mime_type": "application/pdf"}))
    assert telegram.enviados == [(111, tg.MENSAJE_NO_SOPORTADO)] * 2


def test_foto_invalida_avisa_al_cliente(bot, telegram):
    telegram.descargar = lambda file_id: b"GIF89a"
    bot.procesar(mensaje(photo=[{"file_id": "x", "file_size": 6}]))
    assert "JPG, PNG o WEBP" in telegram.enviados[0][1]


def test_ignora_grupos(bot, telegram):
    bot.procesar(mensaje(tipo="group", text="hola"))
    bot.procesar({"update_id": 5, "edited_message": {}})
    assert telegram.enviados == []


def test_falla_de_la_api_avisa_al_cliente(telegram, tienda):
    class VendeCaido:
        def nombre_negocio(self):
            return "Tienda"

        def responder(self, ref, texto, foto=None):
            raise httpx.ConnectError("sin conexión")

    bot = tg.Bot(telegram, VendeCaido(), clave_seudonimo=TOKEN)
    bot.procesar(mensaje(text="hola"))
    assert telegram.enviados == [(111, tg.MENSAJE_FALLA)]


def test_bucle_avanza_el_desplazamiento(cliente, tienda):
    detener = threading.Event()
    telegram = TelegramFalso([[mensaje(update_id=7, text="hola")], []])
    telegram_actualizaciones = telegram.actualizaciones

    def actualizaciones(desde, espera_s=30):
        if len(telegram.desde) == 2:
            detener.set()
        return telegram_actualizaciones(desde, espera_s)

    telegram.actualizaciones = actualizaciones
    bot = tg.Bot(telegram, tg.ClienteVende("tienda-prueba", cliente), clave_seudonimo=TOKEN)
    bot.ejecutar(detener, espera_s=0)
    assert telegram.desde == [0, 8, 8] and len(telegram.enviados) == 1


def test_ref_chat_es_estable_y_depende_de_la_clave():
    assert tg.ref_chat("a", 1) == tg.ref_chat("a", 1)
    assert tg.ref_chat("a", 1) != tg.ref_chat("a", 2) != tg.ref_chat("b", 1)


def test_errores_de_telegram_no_exponen_el_token():
    def responder(request):
        if "getUpdates" in request.url.path:
            raise httpx.ConnectError(f"no se pudo conectar a {request.url}")
        return httpx.Response(200, json={"ok": False, "description": "Unauthorized"})

    api = tg.TelegramAPI(TOKEN, httpx.Client(transport=httpx.MockTransport(responder)))
    for llamada in (lambda: api.actualizaciones(0), lambda: api.enviar_mensaje(1, "x")):
        with pytest.raises(tg.ErrorTelegram) as error:
            llamada()
        assert TOKEN not in str(error.value) and error.value.__cause__ is None
