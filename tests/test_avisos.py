"""Derivación al dueño: marca del modelo, avisos, envío por el canal del dueño y vínculo."""

import re
from datetime import UTC, datetime, timedelta

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import func, select

from app.avisos.base import ErrorNotificacion
from app.avisos.derivacion import Derivacion, enlace_whatsapp, extraer, leer_whatsapp
from app.avisos.servicio import ServicioAvisos
from app.canales.telegram import bot as tg
from app.cuentas import servicio as cuentas
from app.datos.modelos import Aviso, Mensaje, Negocio, RegistroRespuesta
from app.main import crear_app
from app.motor.falso import ProveedorFalso
from app.motor.servicio import MotorConversacional
from tests.test_telegram import TelegramFalso, mensaje
from tests.test_web import CLAVE, ingresar

COMPRA = (
    "¡Genial! El polo negro talla M está a S/ 39.90.\n"
    "<<DERIVAR compra | Polo negro talla M, 1 unidad>>"
)
CONSULTA = "No tengo ese dato.\n<<DERIVAR consulta | Pregunta si hacen envíos a Iquitos>>"


class NotificadorFalso:
    nombre = "falso"

    def __init__(self, falla: bool = False):
        self.enviados: list[tuple[str, str]] = []
        self.falla = falla

    def enviar(self, destino, texto):
        if self.falla:
            raise ErrorNotificacion("Telegram: chat no encontrado")
        self.enviados.append((destino, texto))

    def enlace_vinculo(self, codigo):
        return f"https://t.me/vende_bot?start={codigo}"


# Marca del modelo ---------------------------------------------------------------------------
def test_extrae_la_marca_y_la_quita_del_texto():
    texto, d = extraer(COMPRA)
    assert texto == "¡Genial! El polo negro talla M está a S/ 39.90."
    assert d == Derivacion("compra", "Polo negro talla M, 1 unidad")


@pytest.mark.parametrize(
    "respuesta, motivo",
    [
        ("Hola, ¿en qué te ayudo?", None),
        ("Listo <<derivar CONSULTA|  dato   faltante >>", "consulta"),
        ("Texto <<DERIVAR regalo | algo>>", None),  # motivo desconocido: se quita, no deriva
        ("A <<DERIVAR consulta | x>> B <<DERIVAR compra | y>> C", "compra"),
    ],
)
def test_lee_motivos_validos(respuesta, motivo):
    texto, d = extraer(respuesta)
    assert "DERIVAR" not in texto.upper()
    assert (d.motivo if d else None) == motivo


def test_quita_una_marca_cortada_por_el_limite_de_tokens():
    texto, d = extraer("Te paso con el negocio.\n<<DERIVAR compra | Polo ne")
    assert texto == "Te paso con el negocio." and d is None


def test_normaliza_el_whatsapp():
    assert leer_whatsapp("987 654 321") == "51987654321"
    assert leer_whatsapp("+51 987-654-321") == "51987654321"
    assert leer_whatsapp("  ") is None
    for malo in ("abc", "12345", "9876543210123456"):
        with pytest.raises(ValueError):
            leer_whatsapp(malo)
    assert enlace_whatsapp("51987654321", "Hola, código AB12C") == (
        "https://wa.me/51987654321?text=Hola%2C%20c%C3%B3digo%20AB12C"
    )


# Motor y avisos -----------------------------------------------------------------------------
@pytest.fixture
def notificador():
    return NotificadorFalso()


@pytest.fixture
def avisos(config, sesiones, notificador):
    return ServicioAvisos.en_el_acto(
        config.agente.derivacion, sesiones, notificador=notificador, url_publica="https://vende.pe/"
    )


@pytest.fixture
def motor(config, sesiones, recuperador, avisos):
    def crear(texto, cfg=None):
        return MotorConversacional(
            cfg or config, ProveedorFalso(texto), sesiones, recuperador, avisos=avisos
        )

    return crear


def _negocio(sesiones, tienda, **campos):
    with sesiones() as s:
        negocio = s.get(Negocio, tienda)
        for k, v in campos.items():
            setattr(negocio, k, v)
        s.commit()


def test_intencion_de_compra_crea_aviso_y_da_el_whatsapp(sesiones, tienda, motor, notificador):
    _negocio(sesiones, tienda, whatsapp="51987654321", telegram_dueno="555")
    r = motor(COMPRA).responder(tienda, "lo quiero, ¿cómo pago?", "web")

    assert "<<" not in r.texto and r.aviso is not None
    assert r.texto.startswith("¡Genial! El polo negro talla M está a S/ 39.90.\n\n")
    # Con URL pública, el enlace pasa por /ir/whatsapp para registrar el clic.
    enlace = f"https://vende.pe/ir/whatsapp/tienda-prueba?origen=aviso&aviso={r.aviso.codigo}"
    assert enlace in r.texto
    assert re.fullmatch(r"[A-HJ-NP-Z2-9]{5}", r.aviso.codigo)
    with sesiones() as s:
        aviso = s.scalars(select(Aviso)).one()
        assert (aviso.motivo, aviso.resumen, aviso.estado) == (
            "compra", "Polo negro talla M, 1 unidad", "pendiente",
        )  # fmt: skip
        assert aviso.enviado_en is not None and aviso.detalle_envio is None
        assert s.scalars(select(RegistroRespuesta.derivacion)).one() == "compra"
        # El historial guarda lo que vio el cliente, sin la marca.
        agente = s.scalars(select(Mensaje).where(Mensaje.rol == "agente")).one()
        assert agente.texto == r.texto
    # El dueño recibe el resumen, el código y el enlace a la conversación.
    destino, texto = notificador.enviados[0]
    assert destino == "555" and aviso.codigo in texto and "Polo negro talla M" in texto
    assert f"https://vende.pe/panel/tienda-prueba/conversaciones/{r.conversacion_id}" in texto


def test_sin_whatsapp_pide_el_contacto_al_cliente(sesiones, tienda, motor, notificador):
    r = motor(COMPRA).responder(tienda, "lo quiero", "web")
    assert "déjame tu número de WhatsApp" in r.texto and "wa.me" not in r.texto
    # El dueño no vinculó Telegram: el aviso queda en el panel con el motivo.
    assert notificador.enviados == []
    with sesiones() as s:
        assert (
            s.scalars(select(Aviso.detalle_envio)).one() == "El dueño no vinculó un canal de avisos"
        )


def test_un_aviso_pendiente_por_conversacion(sesiones, tienda, motor, notificador):
    _negocio(sesiones, tienda, telegram_dueno="555")
    r1 = motor(CONSULTA).responder(tienda, "¿envían a Iquitos?", "web")
    r2 = motor(CONSULTA).responder(tienda, "¿y a Tarapoto?", "web", r1.conversacion_id)
    assert r2.aviso.id == r1.aviso.id and len(notificador.enviados) == 1
    # Una consulta que pasa a compra actualiza el aviso y vuelve a avisar al dueño.
    r3 = motor(COMPRA).responder(tienda, "ya, lo compro", "web", r1.conversacion_id)
    assert r3.aviso.id == r1.aviso.id and r3.aviso.codigo == r1.aviso.codigo
    assert len(notificador.enviados) == 2 and "Posible venta" in notificador.enviados[1][1]
    with sesiones() as s:
        aviso = s.scalars(select(Aviso)).one()
        assert aviso.motivo == "compra" and aviso.resumen == "Polo negro talla M, 1 unidad"
        # Atendido el aviso, una nueva derivación abre otro.
        aviso.estado = "atendido"
        s.commit()
    r4 = motor(COMPRA).responder(tienda, "quiero otro", "web", r1.conversacion_id)
    assert r4.aviso.id != r1.aviso.id


def test_evaluacion_y_carga_registran_sin_enviar(sesiones, tienda, motor, notificador):
    _negocio(sesiones, tienda, telegram_dueno="555")
    for canal in ("evaluacion", "carga"):
        motor(COMPRA).responder(tienda, "lo quiero", canal)
    assert notificador.enviados == []
    with sesiones() as s:
        assert s.scalar(select(func.count()).select_from(Aviso)) == 2


def test_una_falla_de_envio_no_afecta_la_respuesta(config, sesiones, tienda, recuperador):
    _negocio(sesiones, tienda, telegram_dueno="555")
    avisos = ServicioAvisos.en_el_acto(
        config.agente.derivacion, sesiones, notificador=NotificadorFalso(falla=True)
    )
    motor = MotorConversacional(
        config, ProveedorFalso(COMPRA), sesiones, recuperador, avisos=avisos
    )
    r = motor.responder(tienda, "lo quiero", "web")
    assert r.registro.resultado == "ok" and r.aviso is not None
    with sesiones() as s:
        aviso = s.scalars(select(Aviso)).one()
        assert aviso.enviado_en is None and "chat no encontrado" in aviso.detalle_envio


def test_derivacion_desactivada_solo_quita_la_marca(config, sesiones, tienda, motor):
    agente = config.agente.model_copy(
        update={"derivacion": config.agente.derivacion.model_copy(update={"habilitada": False})}
    )
    r = motor(COMPRA, config.model_copy(update={"agente": agente})).responder(tienda, "x", "web")
    assert r.texto == "¡Genial! El polo negro talla M está a S/ 39.90." and r.aviso is None
    with sesiones() as s:
        assert s.scalar(select(func.count()).select_from(Aviso)) == 0
        # La intención detectada queda en el registro de la respuesta.
        assert s.scalars(select(RegistroRespuesta.derivacion)).one() == "compra"


# Vínculo del Telegram del dueño -------------------------------------------------------------
def test_vinculo_de_un_solo_uso(sesiones, tienda, avisos):
    with sesiones() as s:
        enlace = avisos.generar_vinculo(s.get(Negocio, tienda))
        s.commit()
    codigo = enlace.split("start=")[1]
    assert codigo.startswith("v_") and len(codigo) <= 64  # límite de Telegram
    with sesiones() as s:
        negocio = ServicioAvisos.vincular(s, codigo, "777")
        assert negocio.id == tienda and negocio.telegram_dueno == "777"
        s.commit()
        assert ServicioAvisos.vincular(s, codigo, "888") is None  # ya se usó


def test_vinculo_vencido(sesiones, tienda, avisos):
    with sesiones() as s:
        negocio = s.get(Negocio, tienda)
        codigo = avisos.generar_vinculo(negocio).split("start=")[1]
        negocio.vinculo_expira = datetime.now(UTC) - timedelta(minutes=1)
        s.commit()
        assert ServicioAvisos.vincular(s, codigo, "777") is None


def test_sin_canal_no_hay_vinculo(config, sesiones, tienda):
    avisos = ServicioAvisos.en_el_acto(config.agente.derivacion, sesiones)
    with sesiones() as s:
        assert avisos.generar_vinculo(s.get(Negocio, tienda)) is None


# API, bot y panel ---------------------------------------------------------------------------
@pytest.fixture
def app_avisos(config, sesiones, codificador, tmp_path, avisos):
    return crear_app(
        config, ProveedorFalso(COMPRA), sesiones, codificador, tmp_path / "medios", avisos=avisos
    )


@pytest.fixture
def cliente(app_avisos):
    return TestClient(app_avisos)


@pytest.fixture
def panel(cliente, sesiones, tienda):
    with sesiones() as s:
        cuentas.crear_usuario(s, s.get(Negocio, tienda), "tienda", CLAVE)
        s.commit()
    ingresar(cliente, "tienda")
    return cliente


def test_bot_vincula_al_dueno_con_start(cliente, sesiones, tienda, avisos):
    with sesiones() as s:
        codigo = avisos.generar_vinculo(s.get(Negocio, tienda)).split("start=")[1]
        s.commit()
    telegram = TelegramFalso()
    bot = tg.Bot(telegram, tg.ClienteVende("tienda-prueba", cliente), clave_seudonimo="k")
    bot.procesar(mensaje(chat_id=4242, text=f"/start {codigo}"))
    assert telegram.enviados == [(4242, tg.MENSAJE_VINCULADO.format(nombre="Tienda Prueba"))]
    bot.procesar(mensaje(chat_id=4242, text=f"/start {codigo}"))
    assert telegram.enviados[-1][1] == tg.MENSAJE_VINCULO_VENCIDO
    with sesiones() as s:
        assert s.get(Negocio, tienda).telegram_dueno == "4242"


def test_api_rechaza_codigo_invalido(cliente, tienda):
    r = cliente.post("/api/avisos/vincular", data={"codigo": "v_falso", "destino": "1"})
    assert r.status_code == 404


def test_panel_lista_avisos_y_marca_atendido(panel, sesiones, tienda):
    r = panel.post("/chat/tienda-prueba", data={"texto": "lo quiero"})
    assert "déjame tu número" in r.text
    pagina = panel.get("/panel/tienda-prueba/avisos").text
    assert "Quiere comprar" in pagina and "Polo negro talla M, 1 unidad" in pagina
    assert 'class="contador"' in pagina  # un pendiente en el menú
    with sesiones() as s:
        aviso = s.scalars(select(Aviso)).one()
    conversacion = panel.get(f"/panel/tienda-prueba/conversaciones/{aviso.conversacion_id}")
    assert conversacion.status_code == 200
    assert "lo quiero" in conversacion.text and aviso.codigo in conversacion.text

    r = panel.post(f"/panel/tienda-prueba/avisos/{aviso.id}/atendido", follow_redirects=False)
    assert r.status_code == 303
    with sesiones() as s:
        assert s.get(Aviso, aviso.id).estado == "atendido"
    assert 'class="contador"' not in panel.get("/panel/tienda-prueba/avisos").text


def test_panel_guarda_el_whatsapp(panel, sesiones, tienda):
    r = panel.post("/panel/tienda-prueba/whatsapp", data={"whatsapp": "987 654 321"})
    assert r.status_code == 200
    with sesiones() as s:
        assert s.get(Negocio, tienda).whatsapp == "51987654321"
    r = panel.post("/panel/tienda-prueba/whatsapp", data={"whatsapp": "abc"})
    assert r.status_code == 422 and "Escribe solo el número" in r.text
    # Con el WhatsApp registrado, el cliente recibe el enlace.
    r = panel.post("/chat/tienda-prueba", data={"texto": "lo quiero"})
    assert 'href="https://vende.pe/ir/whatsapp/tienda-prueba?origen=aviso&amp;aviso=' in r.text
    assert ">Abrir WhatsApp</a>" in r.text and 'target="_blank"' in r.text


def test_panel_conecta_telegram(panel, sesiones, tienda):
    r = panel.post("/panel/tienda-prueba/avisos/telegram")
    assert r.status_code == 200 and "https://t.me/vende_bot?start=v_" in r.text
    codigo = re.search(r"start=(v_[\w-]+)", r.text).group(1)
    assert panel.post("/api/avisos/vincular", data={"codigo": codigo, "destino": "99"}).json() == {
        "negocio": "Tienda Prueba"
    }
    assert "Tu Telegram está conectado" in panel.get("/panel/tienda-prueba/avisos").text
    panel.post("/panel/tienda-prueba/avisos/telegram/quitar")
    with sesiones() as s:
        assert s.get(Negocio, tienda).telegram_dueno is None


def test_panel_no_muestra_avisos_ni_chats_de_otro_negocio(panel, sesiones, catalogo):
    with sesiones() as s:
        otro = catalogo.crear_negocio(s, "Otra Tienda")
        s.commit()
        otro_id = otro.id
    motor = panel.app.state.motor
    r = motor.responder(otro_id, "lo quiero", "web")
    assert panel.get(f"/panel/tienda-prueba/conversaciones/{r.conversacion_id}").status_code == 404
    assert panel.post(f"/panel/tienda-prueba/avisos/{r.aviso.id}/atendido").status_code == 404
