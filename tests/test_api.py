import pytest
from fastapi.testclient import TestClient
from sqlalchemy import select

from app.datos.modelos import Conversacion, RegistroRespuesta
from app.main import crear_app
from app.motor.falso import ProveedorFalso
from tests.test_web import PNG

FOTO = PNG + b"\x01" * 100


@pytest.fixture
def cliente(config, sesiones, codificador, tmp_path):
    return TestClient(crear_app(config, ProveedorFalso(), sesiones, codificador, tmp_path))


def test_datos_del_negocio(cliente, tienda):
    assert cliente.get("/api/tienda-prueba").json() == {
        "slug": "tienda-prueba",
        "nombre": "Tienda Prueba",
    }
    assert cliente.get("/api/no-existe").status_code == 404


def test_mensaje_y_continuidad_por_conversacion_id(cliente, sesiones, tienda):
    r = cliente.post("/api/tienda-prueba/mensajes", data={"texto": "hola"})
    assert r.status_code == 200
    datos = r.json()
    assert datos["texto"].startswith("¡Hola!") and datos["resultado"] == "ok"
    assert datos["t_total_ms"] > 0 and datos["costo_pen"] >= 0
    r = cliente.post(
        "/api/tienda-prueba/mensajes",
        data={"texto": "gracias", "conversacion_id": datos["conversacion_id"]},
    )
    assert r.json()["conversacion_id"] == datos["conversacion_id"]
    with sesiones() as s:
        assert set(s.scalars(select(RegistroRespuesta.canal))) == {"api"}


def test_conversacion_por_referencia_externa(cliente, sesiones, tienda):
    def enviar(**datos):
        datos = {"canal": "telegram", "ref_externa": "chat-a", **datos}
        return cliente.post("/api/tienda-prueba/mensajes", data=datos).json()

    primera = enviar(texto="hola")["conversacion_id"]
    assert enviar(texto="¿tienen polos?")["conversacion_id"] == primera
    # Reinicio sin texto: solo crea la conversación nueva.
    reinicio = enviar(nueva="true")
    assert reinicio["texto"] is None and reinicio["conversacion_id"] != primera
    assert enviar(texto="hola")["conversacion_id"] == reinicio["conversacion_id"]
    otro_chat = enviar(texto="hola", ref_externa="chat-b")["conversacion_id"]
    assert otro_chat not in (primera, reinicio["conversacion_id"])
    with sesiones() as s:
        assert s.get(Conversacion, primera).ref_externa == "chat-a"


def test_mensaje_con_foto(cliente, sesiones, tienda):
    r = cliente.post(
        "/api/tienda-prueba/mensajes",
        data={"texto": "¿tienen algo así?"},
        files={"imagen": ("f.png", FOTO, "image/png")},
    )
    assert r.status_code == 200
    with sesiones() as s:
        assert s.scalars(select(RegistroRespuesta)).one().tiene_imagen


def test_errores(cliente, tienda):
    url = "/api/tienda-prueba/mensajes"
    assert cliente.post(url, data={"texto": " "}).status_code == 422
    assert cliente.post(url, data={"texto": "x", "canal": "web"}).status_code == 422
    assert cliente.post("/api/no-existe/mensajes", data={"texto": "x"}).status_code == 404
    r = cliente.post(url, data={"texto": "x"}, files={"imagen": ("f.gif", b"GIF89a", "x")})
    assert r.status_code == 422 and "JPG, PNG o WEBP" in r.json()["detail"]
