import asyncio
import os

import httpx
import pytest
from sqlalchemy import create_engine, select, text

from app.datos.db import crear_fabrica_sesiones
from app.datos.modelos import Base, Conversacion, RegistroRespuesta
from app.evaluacion import carga
from app.evaluacion.corpus import Consulta
from app.main import crear_app
from app.motor.falso import ProveedorFalso
from tests.test_web import PNG


@pytest.fixture
def sesiones(tmp_path):
    """Como en conftest, pero con SQLite en archivo: la prueba de carga atiende peticiones
    simultáneas en varios hilos, y la base en memoria comparte una sola conexión entre ellos."""
    url = os.environ.get("TEST_DATABASE_URL") or f"sqlite:///{tmp_path / 'carga.db'}"
    argumentos = {} if url.startswith("postgresql") else {"connect_args": {"timeout": 30}}
    motor = create_engine(url, **argumentos)
    if url.startswith("postgresql"):
        with motor.begin() as conexion:
            conexion.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))
    Base.metadata.drop_all(motor)
    Base.metadata.create_all(motor)
    yield crear_fabrica_sesiones(motor)
    Base.metadata.drop_all(motor)
    motor.dispose()


@pytest.fixture
def app(config, sesiones, codificador, tmp_path):
    return crear_app(config, ProveedorFalso(), sesiones, codificador, tmp_path)


@pytest.fixture
def consultas(tmp_path):
    foto = tmp_path / "f.png"
    foto.write_bytes(PNG + b"\x01" * 100)
    textos = [("P1", "precio", "¿precio del jean?"), ("P2", "precio", "¿cuánto el polo?"),
              ("D1", "disponibilidad", "¿hay talla M?")]  # fmt: skip
    lista = [Consulta(i, "tienda-prueba", t, x, "", "r", (), "evaluacion") for i, t, x in textos]
    lista.append(
        Consulta("I1", "tienda-prueba", "imagen", "", "f.png", "r", (), "evaluacion", foto)
    )
    return lista


def correr(app, coro_factory):
    async def principal():
        transporte = httpx.ASGITransport(app=app)
        async with httpx.AsyncClient(transport=transporte, base_url="http://prueba") as http:
            return await coro_factory(http)

    return asyncio.run(principal())


def test_guiones_deterministas_y_por_tipo(consultas):
    texto = carga.Escenario("solo-texto", ("precio", "disponibilidad"))
    g = carga.guiones(consultas, texto, 4, 3, semilla=7)
    assert len(g) == 4 and all(len(c) == 3 for c in g)
    assert all(c.tipo != "imagen" for conv in g for c in conv)
    assert g == carga.guiones(list(reversed(consultas)), texto, 4, 3, semilla=7)
    imagen = carga.guiones(consultas, carga.Escenario("img", ("imagen",)), 2, 2, semilla=7)
    assert {c.id for conv in imagen for c in conv} == {"I1"}
    with pytest.raises(ValueError, match="no tiene consultas"):
        carga.guiones(consultas, carga.Escenario("x", ("recomendacion",)), 1, 1, 7)


def test_escenario_sube_de_nivel_y_mide_capacidad(app, sesiones, tienda, consultas):
    niveles_vistos = []
    resultado = correr(app, lambda http: carga.ejecutar_escenario(
        http, "tienda-prueba", consultas, carga.Escenario("mixto"), [1, 2, 3], mensajes=2,
        umbral_s=10, semilla=1, al_terminar_nivel=lambda n: niveles_vistos.append(n.nivel),
    ))  # fmt: skip
    assert niveles_vistos == [1, 2, 3] and resultado.capacidad == 3
    assert all(n.completo for n in resultado.niveles)
    respuestas = [r for n in resultado.niveles for r in n.respuestas]
    assert len(respuestas) == (1 + 2 + 3) * 2 and all(r.estado == "ok" for r in respuestas)
    assert all(r.costo_pen > 0 and r.t_total_ms is not None for r in respuestas)
    # Cada conversación simulada mantiene su conversación en el PMV (los 2 turnos).
    for nivel in resultado.niveles:
        for conversacion in nivel.conversaciones:
            assert len({r.conversacion_id for r in conversacion}) == 1
    with sesiones() as s:
        assert set(s.scalars(select(RegistroRespuesta.canal))) == {"carga"}
        assert len(s.scalars(select(Conversacion)).all()) == 6

    resumen = carga.resumen_nivel(resultado.niveles[-1])
    assert resumen["atendidas"] == 3 and resumen["estados"] == {"ok": 6}
    assert resumen["tiempo_p95_s"] <= resumen["tiempo_max_s"]
    assert carga.conversaciones_atendidas([resultado]) == 6
    assert carga.costo_modelos([resultado]) == pytest.approx(sum(r.costo_pen for r in respuestas))


def test_nivel_no_atendido_detiene_el_escenario(app, tienda, consultas):
    # Umbral imposible: ninguna respuesta llega a tiempo, el primer nivel ya no se atiende.
    resultado = correr(app, lambda http: carga.ejecutar_escenario(
        http, "tienda-prueba", consultas, carga.Escenario("mixto"), [1, 2], mensajes=3,
        umbral_s=1e-9, semilla=1,
    ))  # fmt: skip
    assert resultado.capacidad == 0 and len(resultado.niveles) == 1
    # El cliente abandona la conversación tras la primera respuesta tardía.
    assert len(resultado.niveles[0].respuestas) == 1


def test_errores_http_y_de_negocio(app, tienda, consultas):
    resultado = correr(app, lambda http: carga.ejecutar_escenario(
        http, "no-existe", consultas, carga.Escenario("mixto"), [1], 2, 10, 1,
    ))  # fmt: skip
    assert resultado.niveles[0].respuestas[0].estado == "http_404" and resultado.capacidad == 0


def test_capacidad_d14_y_solicitudes():
    def escenario(nombre, completos):
        r = carga.ResultadoEscenario(carga.Escenario(nombre))
        for nivel, ok in completos:
            respuestas = [[carga.Respuesta(nombre, nivel, i, 1, "P", "ok" if ok else "red", 10)]
                          for i in range(nivel)]  # fmt: skip
            r.niveles.append(carga.ResultadoNivel(nivel, respuestas, 1, 10))
        return r

    a = escenario("a", [(1, True), (2, True), (4, True), (8, False)])
    b = escenario("b", [(1, True), (2, False)])
    assert (a.capacidad, b.capacidad) == (4, 1)
    assert carga.capacidad_d14([a, b]) == 2.5
    assert carga.solicitudes_previstas(3, [1, 2, 4], 3) == 63
    with pytest.raises(ValueError):
        carga.capacidad_d14([])
