"""Indicadores de la prueba de usabilidad (D2) y de la evaluación del artefacto (D4).

Fórmulas de docs/contexto/02_requisitos_pmv.md:

- D2.2 = (A/B) × 100; A = tareas completadas sin ayuda; B = tareas intentadas.
- D2.3 = ΣAⱼ/m; Aⱼ = errores del participante j; m = participantes.
- D2.4 = ΣTⱼ/m; Tⱼ = tiempo de la configuración del participante j; m = participantes que la
  completan (todas sus tareas sin ayuda).
- D2.5 = 2.5 × [Σ(ítems impares − 1) + Σ(5 − ítems pares)] (Brooke, 1996); criterio ≥ 68.
- D4.1 = V de Aiken, S/[n(c − 1)], con S = Σ(nota − nota mínima) (Aiken, 1985; Escurra, 1988);
  criterio ≥ 0.80.
- D4.2 = (A/B) × 100 sobre los escenarios de importancia alta del árbol de utilidad; criterio 100 %.
"""

from __future__ import annotations

import statistics
from collections.abc import Sequence
from dataclasses import dataclass

CRITERIO_SUS = 68.0
CRITERIO_AIKEN = 0.80


@dataclass(frozen=True)
class Tarea:
    participante: str
    tarea: str
    completada: int  # 1 = sin ayuda, 0 = no
    errores: int
    minutos: float


def puntaje_sus(items: Sequence[int]) -> float:
    """Puntaje SUS (0–100) de un participante a partir de sus 10 respuestas de 1 a 5."""
    if len(items) != 10 or any(not 1 <= x <= 5 for x in items):
        raise ValueError(f"El SUS requiere 10 respuestas de 1 a 5: {list(items)}")
    impares = sum(items[k] - 1 for k in range(0, 10, 2))
    pares = sum(5 - items[k] for k in range(1, 10, 2))
    return 2.5 * (impares + pares)


def v_aiken(notas: Sequence[int], minimo: int = 1, maximo: int = 4) -> float:
    """V = S/[n(c − 1)], con c = categorías de la escala y n = jueces."""
    if not notas or any(not minimo <= x <= maximo for x in notas):
        raise ValueError(f"Notas fuera de la escala {minimo}–{maximo}: {list(notas)}")
    c = maximo - minimo + 1
    return sum(x - minimo for x in notas) / (len(notas) * (c - 1))


def usabilidad(tareas: Sequence[Tarea], sus: dict[str, Sequence[int]]) -> dict:
    """D2.2 a D2.5 a partir de las filas de la hoja de observación y del cuestionario SUS."""
    participantes = sorted({t.participante for t in tareas})
    por_p = {p: [t for t in tareas if t.participante == p] for p in participantes}
    errores = {p: sum(t.errores for t in ts) for p, ts in por_p.items()}
    minutos = {p: round(sum(t.minutos for t in ts), 2) for p, ts in por_p.items()}
    completas = [p for p, ts in por_p.items() if all(t.completada for t in ts)]
    puntajes = {p: puntaje_sus(sus[p]) for p in participantes}
    return {
        "participantes": participantes,
        "errores": errores,
        "minutos": minutos,
        "completadas": {p: sum(t.completada for t in ts) for p, ts in por_p.items()},
        "sus": puntajes,
        "d22": 100 * sum(t.completada for t in tareas) / len(tareas),
        "d23": statistics.fmean(errores.values()),
        "d24": statistics.fmean(minutos[p] for p in completas) if completas else None,
        "d24_de": statistics.stdev(minutos[p] for p in completas) if len(completas) > 1 else None,
        "d24_participantes": completas,
        "d25": statistics.fmean(puntajes.values()),
        "d25_de": statistics.stdev(puntajes.values()) if len(puntajes) > 1 else None,
    }


def escenarios_satisfechos(escenarios: Sequence[dict]) -> dict:
    """D4.2 sobre los escenarios con importancia acordada alta ("A")."""
    altos = [e for e in escenarios if e["importancia"] == "A"]
    if not altos:
        raise ValueError("No hay escenarios de importancia alta.")
    ok = [e for e in altos if e["satisfecho"]]
    return {"altos": len(altos), "satisfechos": len(ok), "d42": 100 * len(ok) / len(altos)}
