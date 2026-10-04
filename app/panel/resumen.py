"""Indicadores de la página de inicio del panel: catálogo, conversaciones y tiempo de respuesta.

Solo cuenta conversaciones de clientes (chat web, Telegram y API), no las de evaluación,
prueba o carga. Los días se agrupan en la hora de Lima (UTC−5, sin horario de verano).
"""

from dataclasses import dataclass
from datetime import UTC, date, datetime, timedelta, timezone

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.datos.modelos import Conversacion, Mensaje, Negocio, RegistroRespuesta

CANALES_CLIENTES = ("web", "telegram", "api")
HORA_LIMA = timezone(timedelta(hours=-5))
DIAS_GRAFICO = 14


@dataclass(frozen=True)
class Consulta:
    momento: datetime
    canal: str
    texto: str
    tiene_imagen: bool


@dataclass(frozen=True)
class Resumen:
    productos: int
    sin_foto: int
    variantes: int
    agotadas: int
    conversaciones_7d: int
    conversaciones_7d_previos: int
    tiempo_medio_s: float | None
    respuestas_7d: int
    por_dia: list[tuple[date, int]]
    ultimas: list[Consulta]

    @property
    def variacion_conversaciones(self) -> float | None:
        """Cambio porcentual frente a los 7 días anteriores (None si antes no hubo)."""
        if not self.conversaciones_7d_previos:
            return None
        previos = self.conversaciones_7d_previos
        return 100 * (self.conversaciones_7d - previos) / previos


def _en_lima(momento: datetime) -> datetime:
    # SQLite devuelve fechas sin zona horaria; se guardaron en UTC.
    return (momento if momento.tzinfo else momento.replace(tzinfo=UTC)).astimezone(HORA_LIMA)


def calcular(sesion: Session, negocio: Negocio, ahora: datetime | None = None) -> Resumen:
    ahora = ahora or datetime.now(UTC)
    hoy = _en_lima(ahora).date()
    desde_grafico = datetime.combine(
        hoy - timedelta(days=DIAS_GRAFICO - 1), datetime.min.time(), HORA_LIMA
    )
    hace_7, hace_14 = ahora - timedelta(days=7), ahora - timedelta(days=14)

    variantes = [v for p in negocio.productos for v in p.variantes]
    de_clientes = (Conversacion.negocio_id == negocio.id) & Conversacion.canal.in_(CANALES_CLIENTES)
    fechas = [
        _en_lima(f)
        for f in sesion.scalars(
            select(Conversacion.creada_en).where(
                de_clientes, Conversacion.creada_en >= min(desde_grafico.astimezone(UTC), hace_14)
            )
        )
    ]
    conteo = {hoy - timedelta(days=i): 0 for i in range(DIAS_GRAFICO)}
    for f in fechas:
        if f.date() in conteo:
            conteo[f.date()] += 1

    tiempos = sesion.execute(
        select(func.avg(RegistroRespuesta.t_total_ms), func.count()).where(
            RegistroRespuesta.negocio_id == negocio.id,
            RegistroRespuesta.canal.in_(CANALES_CLIENTES),
            RegistroRespuesta.resultado == "ok",
            RegistroRespuesta.creado_en >= hace_7,
        )
    ).one()

    ultimas = sesion.execute(
        select(Mensaje.creado_en, Conversacion.canal, Mensaje.texto, Mensaje.tiene_imagen)
        .join(Conversacion, Mensaje.conversacion_id == Conversacion.id)
        .where(de_clientes, Mensaje.rol == "cliente")
        .order_by(Mensaje.creado_en.desc(), Mensaje.id.desc())
        .limit(5)
    ).all()

    return Resumen(
        productos=len(negocio.productos),
        sin_foto=sum(not p.imagenes for p in negocio.productos),
        variantes=len(variantes),
        agotadas=sum(v.stock == 0 for v in variantes),
        conversaciones_7d=sum(_en_lima(hace_7) <= f for f in fechas),
        conversaciones_7d_previos=sum(_en_lima(hace_14) <= f < _en_lima(hace_7) for f in fechas),
        tiempo_medio_s=tiempos[0] / 1000 if tiempos[0] is not None else None,
        respuestas_7d=tiempos[1],
        por_dia=sorted(conteo.items()),
        ultimas=[Consulta(_en_lima(m), c, t, i) for m, c, t, i in ultimas],
    )
