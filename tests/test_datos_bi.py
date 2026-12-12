"""Datos para la analítica: clics a WhatsApp, venta concretada, hora de atención y productos
que vio el cliente antes del aviso."""

from urllib.parse import unquote

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import select

from app.avisos.servicio import ServicioAvisos
from app.datos.modelos import Aviso, ClicWhatsapp, Conversacion, Negocio
from app.interfaz import formato_chat
from app.main import crear_app
from app.motor.falso import ProveedorFalso
from app.motor.servicio import MotorConversacional
from tests.test_fotos import ids  # noqa: F401 (fixture)
from tests.test_web import cliente, panel  # noqa: F401 (fixtures)

COMPRA = "¡Genial!\n<<DERIVAR compra | Polo negro talla M, 1 unidad>>"


def _whatsapp(sesiones, tienda, numero="51987654321"):
    with sesiones() as s:
        s.get(Negocio, tienda).whatsapp = numero
        s.commit()


def _clics(sesiones):
    with sesiones() as s:
        return [(c.origen, c.producto_id, c.aviso_id) for c in s.scalars(select(ClicWhatsapp))]


@pytest.fixture
def web(config, sesiones, codificador, tmp_path):
    return TestClient(crear_app(config, ProveedorFalso(), sesiones, codificador, tmp_path / "m"))


def test_clic_en_un_producto_se_registra_y_redirige(web, sesiones, tienda, ids):  # noqa: F811
    _whatsapp(sesiones, tienda)
    r = web.get(f"/ir/whatsapp/tienda-prueba?origen=producto&producto={ids['polo']}",
                follow_redirects=False)  # fmt: skip
    assert r.status_code == 302
    destino = r.headers["location"]
    assert destino.startswith("https://wa.me/51987654321?text=")
    assert "me interesa «Polo básico cuello redondo»" in unquote(destino)
    assert _clics(sesiones) == [("producto", ids["polo"], None)]

    r = web.get("/ir/whatsapp/tienda-prueba?origen=catalogo", follow_redirects=False)
    assert r.status_code == 302 and "vi el catálogo" in unquote(r.headers["location"])
    assert [c[0] for c in _clics(sesiones)] == ["producto", "catalogo"]


def test_robots_y_enlaces_invalidos_no_cuentan(web, sesiones, tienda, catalogo, ids):  # noqa: F811
    _whatsapp(sesiones, tienda)
    # La vista previa que arma Telegram o WhatsApp no es un clic de una persona.
    for agente in ("TelegramBot (like TwitterBot)", "WhatsApp/2.23.20.0 A"):
        r = web.get("/ir/whatsapp/tienda-prueba?origen=catalogo", headers={"user-agent": agente},
                    follow_redirects=False)  # fmt: skip
        assert r.status_code == 302
    assert _clics(sesiones) == []
    with sesiones() as s:
        otra = catalogo.crear_negocio(s, "Otra Tienda", "")
        s.commit()
    r = web.get("/ir/whatsapp/otra-tienda?origen=catalogo", follow_redirects=False)
    assert r.headers["location"] == "/catalogo/otra-tienda"  # negocio sin WhatsApp
    for consulta in ("origen=producto&producto=999", "origen=aviso&aviso=ZZZZZ", "origen=otro"):
        assert web.get(f"/ir/whatsapp/tienda-prueba?{consulta}").status_code == 404
    assert web.get("/ir/whatsapp/no-existe?origen=catalogo").status_code == 404
    assert _clics(sesiones) == [] and otra.id


def test_el_aviso_lleva_un_enlace_con_registro(config, sesiones, recuperador, tienda, web):
    _whatsapp(sesiones, tienda)
    avisos = ServicioAvisos.en_el_acto(
        config.agente.derivacion, sesiones, url_publica="https://v.pe"
    )
    motor = MotorConversacional(
        config, ProveedorFalso(COMPRA), sesiones, recuperador, avisos=avisos
    )
    r = motor.responder(tienda, "lo quiero", "web")
    codigo = r.aviso.codigo
    assert f"https://v.pe/ir/whatsapp/tienda-prueba?origen=aviso&aviso={codigo}" in r.texto
    destino = web.get(f"/ir/whatsapp/tienda-prueba?origen=aviso&aviso={codigo}",
                      follow_redirects=False).headers["location"]  # fmt: skip
    assert codigo in unquote(destino) and destino.startswith("https://wa.me/51987654321")
    assert _clics(sesiones) == [("aviso", None, r.aviso.id)]
    # En el chat se ve como «Abrir WhatsApp», no como una dirección larga.
    assert ">Abrir WhatsApp</a>" in formato_chat(r.texto)


def test_el_aviso_guarda_los_productos_que_vio_el_cliente(config, sesiones, recuperador, ids):  # noqa: F811
    with sesiones() as s:
        tienda = s.scalar(select(Negocio.id))
    proveedor = ProveedorFalso(f"Mira este polo.\n<<FOTOS P{ids['polo']}>>")
    motor = MotorConversacional(config, proveedor, sesiones, recuperador)
    r = motor.responder(tienda, "¿tienen polos y jeans?", "web")
    proveedor.texto = f"¡Genial!\n<<FOTOS P{ids['jean']}>>\n<<DERIVAR compra | Polo y jean>>"
    r = motor.responder(tienda, "me llevo el polo y el jean", "web", r.conversacion_id)
    with sesiones() as s:
        assert s.get(Aviso, r.aviso.id).productos == [ids["polo"], ids["jean"]]


def test_el_dueno_indica_si_se_vendio(panel, sesiones, tienda):  # noqa: F811
    with sesiones() as s:
        c = Conversacion(negocio_id=tienda, canal="web")
        s.add(c)
        s.flush()
        compra = Aviso(negocio_id=tienda, conversacion_id=c.id, motivo="compra", resumen="Polo",
                       codigo="AAAAA", canal="web")  # fmt: skip
        otra = Aviso(negocio_id=tienda, conversacion_id=c.id, motivo="compra", resumen="Jean",
                     codigo="BBBBB", canal="web")  # fmt: skip
        consulta = Aviso(negocio_id=tienda, conversacion_id=c.id, motivo="consulta",
                         resumen="Envíos", codigo="CCCCC", canal="web")  # fmt: skip
        s.add_all([compra, otra, consulta])
        s.commit()
        ids = compra.id, otra.id, consulta.id
    pagina = panel.get("/panel/tienda-prueba/avisos").text
    assert pagina.count('name="venta" value="si"') == 2 and pagina.count("> Atendido</button>") == 1

    base = "/panel/tienda-prueba/avisos"
    panel.post(f"{base}/{ids[0]}/atendido", data={"venta": "si"}, follow_redirects=False)
    panel.post(f"{base}/{ids[1]}/atendido", data={"venta": "no"}, follow_redirects=False)
    panel.post(f"{base}/{ids[2]}/atendido", follow_redirects=False)
    with sesiones() as s:
        filas = [s.get(Aviso, i) for i in ids]
        assert [a.resultado_venta for a in filas] == ["vendida", "no_vendida", None]
        assert all(a.estado == "atendido" and a.atendido_en is not None for a in filas)
    pagina = panel.get(base).text
    assert ">Vendida<" in pagina and ">No se vendió<" in pagina
