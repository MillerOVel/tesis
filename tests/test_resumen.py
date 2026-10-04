from datetime import UTC, date, datetime, timedelta

from app.datos.modelos import Conversacion, Mensaje, Negocio, RegistroRespuesta
from app.panel import resumen

AHORA = datetime(2026, 10, 10, 15, 0, tzinfo=UTC)  # 10:00 en Lima


def conversacion(s, negocio_id, momento, canal="web", texto="hola", ms=2000):
    c = Conversacion(negocio_id=negocio_id, canal=canal, creada_en=momento)
    s.add(c)
    s.flush()
    m = Mensaje(conversacion_id=c.id, rol="cliente", texto=texto, creado_en=momento)
    s.add(m)
    s.flush()
    s.add(
        RegistroRespuesta(
            conversacion_id=c.id,
            negocio_id=negocio_id,
            mensaje_cliente_id=m.id,
            canal=canal,
            creado_en=momento,
            t_total_ms=ms,
            pen_por_usd=3.4,
            proveedor="falso",
            modelo="falso",
            version_modelo="v",
            temperatura=0,
            vision_habilitada=True,
            huella_config="h",
            resultado="ok",
        )  # fmt: skip
    )


def test_resumen_de_catalogo_y_conversaciones(sesiones, tienda):
    with sesiones() as s:
        conversacion(s, tienda, AHORA - timedelta(hours=1), texto="¿hay jeans?", ms=1000)
        conversacion(s, tienda, AHORA - timedelta(days=2), canal="telegram", ms=3000)
        # 9 días atrás: cuenta en los 7 días previos y en el gráfico, no en los últimos 7.
        conversacion(s, tienda, AHORA - timedelta(days=9))
        # Evaluación y prueba no son clientes.
        conversacion(s, tienda, AHORA - timedelta(hours=2), canal="evaluacion", ms=9000)
        conversacion(s, tienda, AHORA - timedelta(hours=3), canal="prueba")
        s.commit()
        r = resumen.calcular(s, s.get(Negocio, tienda), AHORA)

    assert (r.productos, r.sin_foto, r.variantes, r.agotadas) == (3, 3, 6, 1)
    assert (r.conversaciones_7d, r.conversaciones_7d_previos) == (2, 1)
    assert r.variacion_conversaciones == 100.0
    assert r.tiempo_medio_s == 2.0 and r.respuestas_7d == 2
    assert len(r.por_dia) == resumen.DIAS_GRAFICO and r.por_dia[-1] == (date(2026, 10, 10), 1)
    assert dict(r.por_dia)[date(2026, 10, 8)] == 1 and dict(r.por_dia)[date(2026, 10, 1)] == 1
    assert [u.texto for u in r.ultimas] == ["¿hay jeans?", "hola", "hola"]
    assert r.ultimas[0].canal == "web" and r.ultimas[0].momento.hour == 9


def test_dia_en_hora_de_lima(sesiones, tienda):
    with sesiones() as s:
        # 02:00 UTC del 10 es 21:00 del 9 en Lima.
        conversacion(s, tienda, datetime(2026, 10, 10, 2, 0, tzinfo=UTC))
        s.commit()
        r = resumen.calcular(s, s.get(Negocio, tienda), AHORA)
    assert dict(r.por_dia)[date(2026, 10, 9)] == 1 and dict(r.por_dia)[date(2026, 10, 10)] == 0


def test_sin_actividad(sesiones, tienda):
    with sesiones() as s:
        r = resumen.calcular(s, s.get(Negocio, tienda), AHORA)
    assert r.conversaciones_7d == 0 and r.variacion_conversaciones is None
    assert r.tiempo_medio_s is None and r.ultimas == []
    assert sum(n for _, n in r.por_dia) == 0
