"""Calificación con juez de IA validado contra evaluadores humanos (decisión A4).

Flujo para un conjunto de corridas del arnés (carpetas de `scripts.evaluar`):

1. `preparar_lote`: une las respuestas de todas las carpetas en un lote ciego (sin la variante),
   barajado con semilla y sin duplicados (misma consulta y misma respuesta = una sola fila).
2. El juez llena `correcta` (1/0), `observacion` (E1–E5) y `justificacion` en el lote.
3. `muestra_humana`: elige al azar, estratificado por tipo de consulta, las filas que califican
   por separado los evaluadores humanos (dos, o uno si no hubo un segundo evaluador).
4. `validar`: κ entre humanos (si hay dos) y κ entre el juez y la calificación humana (Cohen,
   1960); ambos deben ser ≥ κ mínimo (Landis y Koch, 1977). Si cumple, `planillas_finales`
   reparte la calificación a cada carpeta (en la muestra prevalece la calificación humana).
"""

from __future__ import annotations

import csv
import random
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

from app.evaluacion import indicadores as ind

COLUMNAS_LOTE = (
    "clave", "negocio", "tipo_consulta", "consulta", "ruta_imagen", "productos_esperados",
    "respuesta_referencia", "respuesta_pmv", "correcta", "observacion", "justificacion",
)  # fmt: skip
COLUMNAS_MUESTRA = (
    "clave", "tipo_consulta", "consulta", "ruta_imagen", "respuesta_referencia", "respuesta_pmv",
    "correcta", "observacion",
)  # fmt: skip


def leer_csv(ruta: Path) -> list[dict]:
    with Path(ruta).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def escribir_csv(ruta: Path, columnas: tuple[str, ...], filas: list[dict]) -> None:
    with Path(ruta).open("w", encoding="utf-8", newline="") as f:
        escritor = csv.DictWriter(f, columnas, lineterminator="\n", extrasaction="ignore")
        escritor.writeheader()
        escritor.writerows(filas)


def preparar_lote(
    carpetas: list[Path], semilla: int, dir_imagenes: Path | None = None
) -> tuple[list[dict], dict[str, list[list[str]]]]:
    """Lote ciego y mapa clave → [[carpeta, ejecucion], …]."""
    unicas: dict[tuple[str, str], dict] = {}
    destinos: dict[tuple[str, str], list[list[str]]] = defaultdict(list)
    for carpeta in carpetas:
        for e in leer_csv(Path(carpeta) / "ejecuciones.csv"):
            if e["resultado"] != "ok":
                continue
            par = (e["consulta_id"], e["respuesta"])
            destinos[par].append([str(carpeta), f"{e['consulta_id']}-{e['repeticion']}"])
            unicas.setdefault(par, e)
    pares = sorted(unicas)
    random.Random(semilla).shuffle(pares)
    planillas = {}
    for carpeta in carpetas:
        for fila in leer_csv(Path(carpeta) / "calificacion_evaluador1.csv"):
            planillas[fila["ejecucion"].rpartition("-")[0]] = fila
    lote, mapa = [], {}
    for n, par in enumerate(pares, start=1):
        e, planilla = unicas[par], planillas[par[0]]
        ruta = planilla["ruta_imagen"]
        clave = f"J{n:04d}"
        lote.append({
            "clave": clave, "negocio": e["negocio"], "tipo_consulta": e["tipo_consulta"],
            "consulta": planilla["consulta"],
            "ruta_imagen": str(dir_imagenes / ruta) if ruta and dir_imagenes else ruta,
            "productos_esperados": e["productos_esperados"],
            "respuesta_referencia": planilla["respuesta_referencia"],
            "respuesta_pmv": e["respuesta"], "correcta": "", "observacion": "",
            "justificacion": "",
        })  # fmt: skip
        mapa[clave] = destinos[par]
    return lote, mapa


def muestra_humana(lote: list[dict], n: int, semilla: int) -> list[dict]:
    """n filas al azar, con asignación proporcional por tipo de consulta (mayor resto)."""
    if n >= len(lote):
        return sorted(lote, key=lambda f: f["clave"])
    por_tipo = defaultdict(list)
    for fila in sorted(lote, key=lambda f: f["clave"]):
        por_tipo[fila["tipo_consulta"]].append(fila)
    cuotas = {t: n * len(g) / len(lote) for t, g in por_tipo.items()}
    asignado = {t: int(c) for t, c in cuotas.items()}
    orden = sorted(cuotas, key=lambda t: (cuotas[t] - asignado[t], t), reverse=True)
    for t in orden[: n - sum(asignado.values())]:
        asignado[t] += 1
    azar = random.Random(semilla)
    elegidas = [f for t in sorted(por_tipo) for f in azar.sample(por_tipo[t], asignado[t])]
    return sorted(elegidas, key=lambda f: f["clave"])


def _calificaciones(filas: list[dict], nombre: str) -> dict[str, ind.Calificacion]:
    """Filas con `clave` y `correcta` → calificaciones (la clave hace de ejecución)."""
    errores, salida = [], {}
    for fila in filas:
        valor = (fila.get("correcta") or "").strip()
        if valor not in ind.VALORES:
            errores.append(f"{nombre}, {fila['clave']}: «correcta» debe ser 1 o 0")
            continue
        salida[fila["clave"]] = ind.Calificacion(
            fila["clave"], fila["clave"], 1, fila.get("tipo_consulta", ""), ind.VALORES[valor]
        )
    if errores:
        raise ind.ErrorPlanilla(errores)
    return salida


@dataclass(frozen=True)
class Validacion:
    humanos: ind.Acuerdo | None  # None si la muestra la calificó un solo evaluador humano
    juez: ind.Acuerdo | None  # None mientras haya desacuerdos humanos sin consenso
    kappa_minimo: float

    @property
    def cumple(self) -> bool:
        return (
            self.juez is not None
            and (self.humanos is None or self.humanos.kappa >= self.kappa_minimo)
            and self.juez.kappa >= self.kappa_minimo
        )

    def como_dict(self) -> dict:
        def acuerdo(a: ind.Acuerdo | None):
            if a is None:
                return None
            return {"kappa": a.kappa, "acuerdo_observado": a.acuerdo_observado,
                    "elementos": a.elementos, "desacuerdos": a.desacuerdos}  # fmt: skip

        return {
            "kappa_minimo": self.kappa_minimo,
            "cumple": self.cumple,
            "evaluadores_humanos": 1 if self.humanos is None else 2,
            "humanos": acuerdo(self.humanos),
            "juez_vs_consenso": acuerdo(self.juez),
        }


def validar(
    lote: list[dict],
    evaluador1: list[dict],
    evaluador2: list[dict] | None,
    consenso: list[dict] | None,
    kappa_minimo: float,
) -> tuple[Validacion, dict[str, ind.Calificacion] | None]:
    """Acuerdo entre humanos y entre el juez y el consenso humano. Devuelve también el
    consenso humano de la muestra (None si faltan desacuerdos por resolver). Con un solo
    evaluador (`evaluador2` None), su calificación hace de referencia humana y no hay κ
    entre humanos."""
    e1 = _calificaciones(evaluador1, "evaluador 1")
    if evaluador2 is None:
        humanos, consenso_humano = None, e1
    else:
        e2 = _calificaciones(evaluador2, "evaluador 2")
        humanos = ind.comparar(e1, e2)
        cons = _calificaciones(consenso, "consenso") if consenso else {}
        if any(c not in cons for c in humanos.desacuerdos):
            return Validacion(humanos, None, kappa_minimo), None
        consenso_humano = ind.consolidar(e1, e2, cons)
    juez = _calificaciones(lote, "juez")
    faltan = consenso_humano.keys() - juez.keys()
    if faltan:
        raise ind.ErrorPlanilla([f"El juez no calificó filas de la muestra: {sorted(faltan)[:10]}"])
    acuerdo_juez = ind.comparar({k: juez[k] for k in consenso_humano}, consenso_humano)
    return Validacion(humanos, acuerdo_juez, kappa_minimo), consenso_humano


def planillas_sin_muestra(
    lote: list[dict], mapa: dict[str, list[list[str]]]
) -> dict[str, list[dict]]:
    """Planillas finales de un lote calificado solo por el juez, cuando su validación con
    humanos se hizo en otro lote con el mismo juez y los mismos criterios. Exige que el juez
    haya calificado todas las filas."""
    _calificaciones(lote, "juez")
    return planillas_finales(lote, mapa, {})


def planillas_finales(
    lote: list[dict],
    mapa: dict[str, list[list[str]]],
    consenso_humano: dict[str, ind.Calificacion],
) -> dict[str, list[dict]]:
    """Por carpeta, las filas de su planilla con la calificación final (juez, o consenso humano
    en las filas de la muestra). Conserva el orden y las columnas de la planilla del arnés."""
    final = {}
    for fila in lote:
        calif = consenso_humano.get(fila["clave"])
        correcta = str(calif.correcta) if calif else fila["correcta"].strip()
        observacion = "" if correcta == "1" else fila["observacion"].strip()
        for carpeta, ejecucion in mapa[fila["clave"]]:
            final[(carpeta, ejecucion)] = (correcta, observacion)
    salida = {}
    for carpeta in sorted({c for c, _ in final}):
        filas = leer_csv(Path(carpeta) / "calificacion_evaluador1.csv")
        for f in filas:
            f["correcta"], f["observacion"] = final.get((carpeta, f["ejecucion"]), ("", ""))
        salida[carpeta] = filas
    return salida
