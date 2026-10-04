"""Indicadores de resolución (D3) a partir de las planillas de calificación.

Fórmulas de docs/contexto/02_requisitos_pmv.md:

- Acuerdo entre evaluadores: kappa de Cohen (1960), κ = (pₒ − pₑ) / (1 − pₑ); criterio ≥ 0.61
  (Landis y Koch, 1977).
- D3.1 = (A/B) × 100; A = consultas resueltas por completo; B = consultas evaluadas. ≥ 65 %.
- D3.2 = (A/B) × 100 sobre las consultas con imagen. ≥ 65 %.
- D3.3 = D3.2(multimodal) − D3.2(solo texto), mismas consultas con visión activada y
  desactivada. > 0 pp.

Cada indicador se calcula por repetición (5 en el protocolo) y se informa su media y su
desviación estándar entre repeticiones.
"""

from __future__ import annotations

import csv
import statistics
from collections import Counter
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path

UMBRAL_KAPPA = 0.61
CRITERIO_RESOLUCION_PCT = 65.0
VALORES = {"1": 1, "0": 0}


class ErrorPlanilla(ValueError):
    def __init__(self, errores: list[str]) -> None:
        self.errores = errores
        super().__init__("\n".join(errores))


@dataclass(frozen=True)
class Calificacion:
    ejecucion: str  # "<consulta>-<repetición>", como la exporta el arnés
    consulta_id: str
    repeticion: int
    tipo: str
    correcta: int  # 1 = correcta, 0 = incorrecta


def kappa_cohen(a: Sequence[int], b: Sequence[int]) -> float:
    """κ = (pₒ − pₑ) / (1 − pₑ). pₒ: proporción de acuerdo observada; pₑ: acuerdo esperado
    por azar, Σₖ p₁(k)·p₂(k) con las proporciones de cada evaluador por categoría."""
    if len(a) != len(b) or not a:
        raise ValueError("Las dos calificaciones deben tener el mismo número de elementos (> 0).")
    n = len(a)
    observado = sum(x == y for x, y in zip(a, b, strict=True)) / n
    cuenta_a, cuenta_b = Counter(a), Counter(b)
    esperado = sum(cuenta_a[k] * cuenta_b[k] for k in cuenta_a.keys() | cuenta_b.keys()) / n**2
    if esperado == 1:
        # Ambos usaron una sola y la misma categoría en todo: acuerdo perfecto.
        return 1.0
    return (observado - esperado) / (1 - esperado)


def leer_planilla(ruta: str | Path) -> dict[str, Calificacion]:
    """Lee una planilla calificada (columna `correcta` con 1 o 0 en todas las filas)."""
    ruta = Path(ruta)
    with ruta.open(encoding="utf-8-sig", newline="") as f:
        filas = list(csv.DictReader(f))
    calificaciones, errores = {}, []
    for linea, fila in enumerate(filas, start=2):
        ejecucion = (fila.get("ejecucion") or "").strip()
        valor = (fila.get("correcta") or "").strip()
        consulta, _, repeticion = ejecucion.rpartition("-")
        if not consulta or not repeticion.isdigit():
            errores.append(f"{ruta.name}, línea {linea}: ejecución «{ejecucion}» no válida")
            continue
        if valor not in VALORES:
            errores.append(
                f"{ruta.name}, línea {linea} ({ejecucion}): «correcta» debe ser 1 o 0"
                + (f", no «{valor}»" if valor else " (está vacía)")
            )
            continue
        calificaciones[ejecucion] = Calificacion(
            ejecucion, consulta, int(repeticion), (fila.get("tipo_consulta") or "").strip(),
            VALORES[valor],
        )  # fmt: skip
    if errores:
        raise ErrorPlanilla(errores)
    if not calificaciones:
        raise ErrorPlanilla([f"{ruta.name}: la planilla no tiene filas"])
    return calificaciones


@dataclass(frozen=True)
class Acuerdo:
    kappa: float
    acuerdo_observado: float
    elementos: int
    desacuerdos: list[str]

    @property
    def cumple(self) -> bool:
        return self.kappa >= UMBRAL_KAPPA


def comparar(evaluador1: dict[str, Calificacion], evaluador2: dict[str, Calificacion]) -> Acuerdo:
    if evaluador1.keys() != evaluador2.keys():
        faltan = sorted(evaluador1.keys() ^ evaluador2.keys())
        raise ErrorPlanilla([f"Las planillas no califican las mismas ejecuciones: {faltan[:10]}"])
    ids = sorted(evaluador1)
    a = [evaluador1[i].correcta for i in ids]
    b = [evaluador2[i].correcta for i in ids]
    return Acuerdo(
        kappa=kappa_cohen(a, b),
        acuerdo_observado=sum(x == y for x, y in zip(a, b, strict=True)) / len(ids),
        elementos=len(ids),
        desacuerdos=[i for i, x, y in zip(ids, a, b, strict=True) if x != y],
    )


def consolidar(
    evaluador1: dict[str, Calificacion],
    evaluador2: dict[str, Calificacion],
    consenso: dict[str, Calificacion] | None = None,
) -> dict[str, Calificacion]:
    """Calificación final: la coincidente o, si discrepan, la acordada por consenso."""
    consenso = consenso or {}
    pendientes = [
        i for i in evaluador1 if evaluador1[i].correcta != evaluador2[i].correcta
        and i not in consenso
    ]  # fmt: skip
    if pendientes:
        raise ErrorPlanilla(
            [f"Faltan {len(pendientes)} desacuerdos por resolver: {pendientes[:10]}"]
        )
    return {i: consenso.get(i, c) for i, c in evaluador1.items()}


def porcentaje(aciertos: int, total: int) -> float:
    return 100 * aciertos / total


def _estadisticos(por_repeticion: dict[int, float]) -> dict:
    valores = list(por_repeticion.values())
    return {
        "por_repeticion": por_repeticion,
        "media": statistics.fmean(valores) if valores else None,
        "de": (statistics.stdev(valores) if len(valores) > 1 else 0.0) if valores else None,
    }


def resolucion(calificaciones: dict[str, Calificacion], tipo: str | None = None) -> dict:
    """(A/B) × 100 por repetición; con `tipo="imagen"` es D3.2, sin filtro es D3.1."""
    por_repeticion = {}
    for rep in sorted({c.repeticion for c in calificaciones.values()}):
        grupo = [
            c for c in calificaciones.values()
            if c.repeticion == rep and (tipo is None or c.tipo == tipo)
        ]  # fmt: skip
        if grupo:
            por_repeticion[rep] = porcentaje(sum(c.correcta for c in grupo), len(grupo))
    return _estadisticos(por_repeticion)


def ganancia_multimodal(con_vision: dict, sin_vision: dict) -> dict:
    """D3.3 = D3.2(multimodal) − D3.2(solo texto), en puntos porcentuales, por repetición."""
    con, sin = con_vision["por_repeticion"], sin_vision["por_repeticion"]
    comunes = sorted(con.keys() & sin.keys())
    if not comunes:
        raise ValueError("Las corridas con y sin visión no comparten repeticiones.")
    return _estadisticos({r: con[r] - sin[r] for r in comunes})
