"""Indicadores D3.1–D3.3, tipología de errores, D1.3 y costo por respuesta de la evaluación final.

Lee las carpetas que deja `scripts.evaluar --evaluacion-final` (con y sin visión), ya calificadas
con `scripts.juez aplicar` (calificacion_juez_ia.csv y validacion_juez.json). Devuelve las mismas
claves que generar.py calcula con datos ilustrativos, para que latex.py no cambie de entrada.
"""

import csv
import json
import re
import statistics
from collections import defaultdict
from pathlib import Path

from app.evaluacion.indicadores import ganancia_multimodal, resolucion
from scripts.indicadores import evaluar_carpeta

TIPOS = ["disponibilidad", "caracteristicas", "precio", "recomendacion", "imagen"]
ERRORES = ["E1", "E2", "E3", "E4", "E5"]


def _leer(ruta: Path) -> list[dict]:
    with ruta.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def _de(valores: list[float]) -> float:
    return statistics.stdev(valores) if len(valores) > 1 else 0.0


def _est(d: dict) -> dict:
    return {"media": round(d["media"], 1), "de": round(d["de"], 1),
            "reps": [round(v, 1) for v in d["por_repeticion"].values()]}  # fmt: skip


def _tipologia(carpeta: Path) -> tuple[int, dict[str, int]]:
    conteo = dict.fromkeys(ERRORES, 0)
    incorrectas = 0
    for fila in _leer(carpeta / "calificacion_juez_ia.csv"):
        if fila["correcta"].strip() != "0":
            continue
        incorrectas += 1
        codigo = re.search(r"E[1-5]", fila["observacion"])
        if codigo:
            conteo[codigo.group()] += 1
    return incorrectas, conteo


def _tiempos(carpeta: Path) -> tuple[dict, float]:
    ok = [e for e in _leer(carpeta / "ejecuciones.csv") if e["resultado"] == "ok"]
    s = lambda e, campo: float(e[campo] or 0) / 1000  # noqa: E731
    por_rep = defaultdict(list)
    for e in ok:
        por_rep[int(e["repeticion"])].append(s(e, "t_total_ms"))
    medias = [statistics.fmean(por_rep[r]) for r in sorted(por_rep)]
    todos = sorted(s(e, "t_total_ms") for e in ok)
    imagen = [e for e in ok if e["tipo_consulta"] == "imagen"]
    d13 = {
        "media": round(statistics.fmean(medias), 2), "de": round(_de(medias), 2),
        "reps": [round(x, 2) for x in medias],
        "texto": round(statistics.fmean(s(e, "t_total_ms") for e in ok if e["tipo_consulta"] != "imagen"), 2),
        "imagen": round(statistics.fmean(s(e, "t_total_ms") for e in imagen), 2),
        "p95": round(todos[int(0.95 * len(todos))], 2), "max": round(todos[-1], 2),
        "etapa_imagen": round(statistics.fmean(s(e, "t_imagen_ms") for e in imagen), 2),
        "etapa_recuperacion": round(statistics.fmean(s(e, "t_recuperacion_ms") for e in ok), 2),
        "etapa_generacion": round(statistics.fmean(s(e, "t_generacion_ms") for e in ok), 2),
        "respuestas": len(ok),
        "errores": sum(1 for e in _leer(carpeta / "ejecuciones.csv") if e["resultado"] != "ok"),
    }  # fmt: skip
    costo = statistics.fmean(float(e["costo_pen"]) for e in ok)
    return d13, costo


def cargar(con_vision: Path, sin_vision: Path) -> dict:
    validacion = json.loads((con_vision / "validacion_juez.json").read_text("utf-8"))
    juez = validacion["juez_vs_consenso"]
    _, califs = evaluar_carpeta(con_vision)
    _, califs_sin = evaluar_carpeta(sin_vision)
    d32, d32_sin = resolucion(califs, "imagen"), resolucion(califs_sin, "imagen")
    incorrectas, tipologia = _tipologia(con_vision)
    d13, costo = _tiempos(con_vision)
    resumen = json.loads((con_vision / "resumen.json").read_text("utf-8"))
    return {
        "calificacion": "juez",
        "kappa": round(juez["kappa"], 3),
        "acuerdo": round(100 * juez["acuerdo_observado"], 1),
        "desacuerdos": len(juez["desacuerdos"]),
        "muestra_humana": juez["elementos"],
        "evaluadores_humanos": validacion.get("evaluadores_humanos", 1),
        "ejecuciones_calificadas": len(califs),
        "d31": _est(resolucion(califs)), "d32": _est(d32), "d32_sin": _est(d32_sin),
        "d33": _est(ganancia_multimodal(d32, d32_sin)),
        "por_tipo": {t: _est(resolucion(califs, t)) for t in TIPOS},
        "incorrectas": incorrectas, "tipologia": tipologia,
        "d13": d13, "costo_respuesta_media": round(costo, 5),
        "evaluacion_final": {"modelo": resumen["modelo"], "huella": resumen["huella_config"],
                             "sha256_corpus": resumen["sha256_corpus"],
                             "fecha": resumen["fecha"], "repeticiones": resumen["repeticiones"]},
    }  # fmt: skip
