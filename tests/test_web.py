import re

from fastapi.testclient import TestClient
from sqlalchemy import func, select

from app.datos.modelos import RegistroRespuesta
from app.main import crear_app
from app.motor.falso import ProveedorFalso


def test_chat_web_responde_hola(config, sesiones):
    cliente = TestClient(crear_app(config, ProveedorFalso(), sesiones))
    assert "Chat de prueba" in cliente.get("/").text

    r = cliente.post("/chat", data={"texto": "hola"})
    assert r.status_code == 200
    assert "¡Hola! ¿En qué te puedo ayudar?" in r.text
    assert "S/" in r.text and "tokens" in r.text
    conversacion_id = re.search(r'value="([0-9a-f-]{36})"', r.text).group(1)

    cliente.post("/chat", data={"texto": "gracias", "conversacion_id": conversacion_id})
    with sesiones() as s:
        assert s.scalar(select(func.count()).select_from(RegistroRespuesta)) == 2
        ids = set(s.scalars(select(RegistroRespuesta.conversacion_id)))
        assert ids == {conversacion_id}


def test_rechaza_mensaje_vacio(config, sesiones):
    cliente = TestClient(crear_app(config, ProveedorFalso(), sesiones))
    assert cliente.post("/chat", data={"texto": ""}).status_code == 422


def test_salud_expone_huella(config, sesiones):
    cliente = TestClient(crear_app(config, ProveedorFalso(), sesiones))
    assert cliente.get("/salud").json()["huella_config"] == config.huella
