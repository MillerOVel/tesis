"""Arnés de evaluación: ejecuta consultas del corpus en el motor y resume tiempos, costos y
acierto de la recuperación.

Cada consulta se ejecuta `repeticiones` veces (5 en el protocolo), cada vez en una
conversación nueva. Los indicadores de resolución (D3.1–D3.3) no se calculan aquí: salen de
la calificación de dos evaluadores sobre la planilla que exporta este módulo.
"""

from __future__ import annotations

import csv
import hashlib
import json
import statistics
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path

from sqlalchemy import select
from sqlalchemy.orm import sessionmaker

from app.config import Configuracion
from app.datos.modelos import Negocio
from app.evaluacion.corpus import TIPOS, Consulta, normalizar
from app.motor.servicio import MotorConversacional
from app.vision.imagenes import ImagenInvalida

CANAL = "evaluacion"
SECCIONES_VARIABLES = ("generacion", "recuperacion", "vision", "agente")


class ErrorVariante(ValueError):
    pass


def aplicar_variante(config: Configuracion, cambios: dict[str, dict]) -> Configuracion:
    """Configuración con `cambios` por sección (p. ej. {"vision": {"estrategia": "clip"}}).

    Valida los valores y recalcula la huella, para que cada respuesta registrada identifique
    exactamente la configuración que la produjo. Los prompts se cambian en sus archivos.
    """
    actualizacion = {}
    for seccion, valores in (cambios or {}).items():
        if seccion not in SECCIONES_VARIABLES:
            raise ErrorVariante(f"Sección no variable: {seccion}")
        if any(clave.startswith("prompt") for clave in valores):
            raise ErrorVariante("Los prompts se cambian editando sus archivos en config/prompts.")
        actual = getattr(config, seccion)
        desconocidas = set(valores) - set(type(actual).model_fields)
        if desconocidas:
            raise ErrorVariante(f"{seccion}: parámetros desconocidos {sorted(desconocidas)}")
        actualizacion[seccion] = type(actual).model_validate({**actual.model_dump(), **valores})
    if not actualizacion:
        return config
    canonico = json.dumps(cambios, sort_keys=True, ensure_ascii=False)
    huella = hashlib.sha256(f"{config.huella}\0{canonico}".encode()).hexdigest()
    nueva = config.model_copy(update={**actualizacion, "huella": huella})
    try:
        nueva.precios.de(nueva.generacion.modelo)
    except ValueError as exc:
        raise ErrorVariante(str(exc)) from exc
    return nueva


@dataclass
class Ejecucion:
    consulta: Consulta
    repeticion: int
    conversacion_id: str | None
    respuesta: str
    resultado: str
    t_total_ms: float = 0.0
    t_imagen_ms: float | None = None
    t_recuperacion_ms: float | None = None
    t_generacion_ms: float | None = None
    tokens_entrada: int = 0
    tokens_salida: int = 0
    costo_pen: float = 0.0
    productos_recuperados: list[str] = field(default_factory=list)
    # Algún producto esperado entre los recuperados; None si la consulta no espera productos.
    acierto_recuperacion: bool | None = None
    detalle_error: str | None = None


def ejecutar(
    motor: MotorConversacional,
    sesiones: sessionmaker,
    consultas: list[Consulta],
    repeticiones: int,
    al_avanzar: Callable[[int, int, Ejecucion], None] | None = None,
    pausa: Callable[[], None] | None = None,
) -> list[Ejecucion]:
    """Ejecuta cada consulta `repeticiones` veces (una pasada completa por repetición)."""
    catalogos = _catalogos(sesiones, {c.negocio for c in consultas})
    total, ejecuciones = len(consultas) * repeticiones, []
    for repeticion in range(1, repeticiones + 1):
        for consulta in consultas:
            if pausa and ejecuciones:
                pausa()
            ejecucion = _ejecutar_una(motor, catalogos[consulta.negocio], consulta, repeticion)
            ejecuciones.append(ejecucion)
            if al_avanzar:
                al_avanzar(len(ejecuciones), total, ejecucion)
    return ejecuciones


@dataclass(frozen=True)
class _Catalogo:
    negocio_id: int
    nombres: dict[int, str]


def _catalogos(sesiones: sessionmaker, slugs: set[str]) -> dict[str, _Catalogo]:
    catalogos = {}
    with sesiones() as sesion:
        for slug in slugs:
            negocio = sesion.scalar(select(Negocio).where(Negocio.slug == slug))
            if negocio is None:
                raise LookupError(f"El negocio «{slug}» no existe en el PMV")
            catalogos[slug] = _Catalogo(negocio.id, {p.id: p.nombre for p in negocio.productos})
    return catalogos


def _ejecutar_una(
    motor: MotorConversacional, catalogo: _Catalogo, consulta: Consulta, repeticion: int
) -> Ejecucion:
    imagen = consulta.imagen.read_bytes() if consulta.imagen else None
    try:
        resultado = motor.responder(catalogo.negocio_id, consulta.texto, CANAL, imagen=imagen)
    except ImagenInvalida as exc:
        return Ejecucion(consulta, repeticion, None, "", "error", detalle_error=str(exc))
    r = resultado.registro
    recuperados = [
        catalogo.nombres.get(f["ref_id"], f"#{f['ref_id']}")
        for f in r.fragmentos_recuperados or []
        if f["tipo"] == "producto"
    ]
    esperados = {normalizar(p) for p in consulta.productos_esperados}
    return Ejecucion(
        consulta=consulta,
        repeticion=repeticion,
        conversacion_id=resultado.conversacion_id,
        respuesta=resultado.texto,
        resultado=r.resultado,
        t_total_ms=r.t_total_ms,
        t_imagen_ms=r.t_imagen_ms,
        t_recuperacion_ms=r.t_recuperacion_ms,
        t_generacion_ms=r.t_generacion_ms,
        tokens_entrada=r.tokens_entrada,
        tokens_salida=r.tokens_salida,
        costo_pen=r.costo_pen,
        productos_recuperados=recuperados,
        acierto_recuperacion=(
            bool(esperados & {normalizar(p) for p in recuperados}) if esperados else None
        ),
        detalle_error=r.detalle_error,
    )


# Resumen ----------------------------------------------------------------------------------
def _estadisticos(valores: list[float]) -> dict[str, float | None]:
    if not valores:
        return {"media": None, "de": None, "min": None, "max": None}
    return {
        "media": statistics.fmean(valores),
        # Desviación estándar muestral; 0 con un solo valor.
        "de": statistics.stdev(valores) if len(valores) > 1 else 0.0,
        "min": min(valores),
        "max": max(valores),
    }


def resumir(ejecuciones: list[Ejecucion]) -> dict[str, dict]:
    """Por tipo de consulta y en total: tiempo (s) y costo (S/) por respuesta, con media,
    desviación estándar, mínimo y máximo; acierto de la recuperación (%) por repetición, con
    su media y desviación estándar entre repeticiones."""
    resumen = {}
    for tipo in (*TIPOS, "total"):
        grupo = [e for e in ejecuciones if tipo in (e.consulta.tipo, "total")]
        if not grupo:
            continue
        ok = [e for e in grupo if e.resultado == "ok"]
        por_repeticion = {}
        for rep in sorted({e.repeticion for e in grupo}):
            con_esperados = [
                e for e in grupo if e.repeticion == rep and e.acierto_recuperacion is not None
            ]
            if con_esperados:
                aciertos = sum(e.acierto_recuperacion for e in con_esperados)
                por_repeticion[rep] = 100 * aciertos / len(con_esperados)
        acierto = _estadisticos(list(por_repeticion.values()))
        resumen[tipo] = {
            "consultas": len({e.consulta.id for e in grupo}),
            "ejecuciones": len(grupo),
            "errores": len(grupo) - len(ok),
            "tiempo_s": _estadisticos([e.t_total_ms / 1000 for e in ok]),
            "costo_pen": _estadisticos([e.costo_pen for e in ok]),
            "acierto_recuperacion_pct": {
                "por_repeticion": por_repeticion,
                "media": acierto["media"],
                "de": acierto["de"],
            },
        }
    return resumen


# Archivos ---------------------------------------------------------------------------------
COLUMNAS_EJECUCIONES = (
    "consulta_id", "negocio", "tipo_consulta", "particion", "repeticion", "conversacion_id",
    "resultado", "t_total_ms", "t_imagen_ms", "t_recuperacion_ms", "t_generacion_ms",
    "tokens_entrada", "tokens_salida", "costo_pen", "productos_esperados",
    "productos_recuperados", "acierto_recuperacion", "respuesta", "detalle_error",
)  # fmt: skip

COLUMNAS_PLANILLA = (
    "ejecucion", "tipo_consulta", "consulta", "ruta_imagen", "respuesta_referencia",
    "respuesta_pmv", "correcta", "observacion",
)  # fmt: skip


def _escribir(ruta: Path, columnas: tuple[str, ...], filas: list[list]) -> None:
    with Path(ruta).open("w", encoding="utf-8", newline="") as f:
        escritor = csv.writer(f, lineterminator="\n")
        escritor.writerow(columnas)
        escritor.writerows(filas)


def exportar_ejecuciones(ejecuciones: list[Ejecucion], ruta: Path) -> None:
    def opcional(valor):
        return "" if valor is None else valor

    _escribir(
        ruta,
        COLUMNAS_EJECUCIONES,
        [
            [
                e.consulta.id,
                e.consulta.negocio,
                e.consulta.tipo,
                e.consulta.particion or "",
                e.repeticion,
                e.conversacion_id or "",
                e.resultado,
                round(e.t_total_ms, 1),
                opcional(e.t_imagen_ms),
                opcional(e.t_recuperacion_ms),
                opcional(e.t_generacion_ms),
                e.tokens_entrada,
                e.tokens_salida,
                round(e.costo_pen, 6),
                ";".join(e.consulta.productos_esperados),
                ";".join(e.productos_recuperados),
                {True: 1, False: 0, None: ""}[e.acierto_recuperacion],
                e.respuesta,
                e.detalle_error or "",
            ]  # fmt: skip
            for e in ejecuciones
        ],
    )


def exportar_planilla(ejecuciones: list[Ejecucion], ruta: Path) -> None:
    """Planilla para un evaluador: en `correcta` escribe 1 (correcta) o 0 (incorrecta) según
    la respuesta de referencia. Cada evaluador califica su propia copia, sin ver la otra."""
    _escribir(
        ruta,
        COLUMNAS_PLANILLA,
        [
            [
                f"{e.consulta.id}-{e.repeticion}",
                e.consulta.tipo,
                e.consulta.texto,
                e.consulta.ruta_imagen,
                e.consulta.respuesta_referencia,
                e.respuesta,
                "",
                "",
            ]  # fmt: skip
            for e in ejecuciones
        ],
    )
