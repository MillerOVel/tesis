"""Calcula el acuerdo entre evaluadores y los indicadores D3 desde las planillas calificadas.

    python -m scripts.indicadores CARPETA_CON_VISION [--sin-vision CARPETA_SIN_VISION]

Cada CARPETA es la que dejó `scripts.evaluar` (con `calificacion_evaluador1.csv` y
`calificacion_evaluador2.csv` ya llenas: 1 = correcta, 0 = incorrecta). Si los evaluadores
discrepan, el script genera `desacuerdos.csv`: se resuelven por consenso, se llena la columna
`correcta` y se guarda como `consenso.csv` en la misma carpeta. Escribe `indicadores_d3.json`.

Si la carpeta tiene `calificacion_juez_ia.csv` (de `scripts.juez validar`), usa esa calificación
y el acuerdo registrado en `validacion_juez.json` (κ entre humanos o, si la muestra la calificó
un solo evaluador, κ entre el juez y ese evaluador).
"""

import argparse
import csv
import json
import sys
from pathlib import Path

from app.evaluacion import indicadores as ind


def formato(estad: dict, unidad: str = "%") -> str:
    if estad["media"] is None:
        return "—"
    reps = ", ".join(f"{v:.1f}" for v in estad["por_repeticion"].values())
    return f"{estad['media']:.1f}{unidad} ± {estad['de']:.1f}  (repeticiones: {reps})"


def leer_respuestas(carpeta: Path) -> dict[str, dict]:
    with (carpeta / "calificacion_evaluador1.csv").open(encoding="utf-8-sig", newline="") as f:
        return {fila["ejecucion"]: fila for fila in csv.DictReader(f)}


def escribir_desacuerdos(carpeta: Path, acuerdo: ind.Acuerdo, e1: dict, e2: dict) -> Path:
    filas = leer_respuestas(carpeta)
    ruta = carpeta / "desacuerdos.csv"
    with ruta.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["ejecucion", "tipo_consulta", "consulta", "respuesta_referencia",
                    "respuesta_pmv", "evaluador1", "evaluador2", "correcta"])  # fmt: skip
        for i in acuerdo.desacuerdos:
            fila = filas[i]
            w.writerow([i, fila["tipo_consulta"], fila["consulta"], fila["respuesta_referencia"],
                        fila["respuesta_pmv"], e1[i].correcta, e2[i].correcta, ""])  # fmt: skip
    return ruta


def evaluar_carpeta(carpeta: Path) -> tuple[ind.Acuerdo, dict[str, ind.Calificacion]]:
    if (carpeta / "calificacion_juez_ia.csv").exists():
        validacion = json.loads((carpeta / "validacion_juez.json").read_text("utf-8"))
        if not validacion["cumple"]:
            raise ind.ErrorPlanilla(["La validación del juez no cumple el κ mínimo."])
        h = validacion["humanos"] or validacion["juez_vs_consenso"]
        acuerdo = ind.Acuerdo(h["kappa"], h["acuerdo_observado"], h["elementos"], [])
        return acuerdo, ind.leer_planilla(carpeta / "calificacion_juez_ia.csv")
    e1 = ind.leer_planilla(carpeta / "calificacion_evaluador1.csv")
    e2 = ind.leer_planilla(carpeta / "calificacion_evaluador2.csv")
    acuerdo = ind.comparar(e1, e2)
    consenso_ruta = carpeta / "consenso.csv"
    consenso = ind.leer_planilla(consenso_ruta) if consenso_ruta.exists() else None
    if acuerdo.desacuerdos and consenso is None:
        ruta = escribir_desacuerdos(carpeta, acuerdo, e1, e2)
        n = len(acuerdo.desacuerdos)
        raise ind.ErrorPlanilla(
            [
                f"κ = {acuerdo.kappa:.3f}. Hay {n} desacuerdos entre evaluadores.",
                f"Resuélvelos por consenso en {ruta}, llena «correcta» y guárdalo como "
                f"{consenso_ruta.name} en la misma carpeta.",
            ]
        )
    return acuerdo, ind.consolidar(e1, e2, consenso)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("carpeta", type=Path, help="corrida con visión (o la única corrida)")
    parser.add_argument("--sin-vision", type=Path, help="corrida con visión desactivada (D3.3)")
    args = parser.parse_args()
    try:
        acuerdo, califs = evaluar_carpeta(args.carpeta)
        validacion_juez = args.carpeta / "validacion_juez.json"
        salida = {
            "calificacion": "juez de IA validado" if validacion_juez.exists() else "humana",
            "kappa": acuerdo.kappa,
            "acuerdo_observado": acuerdo.acuerdo_observado,
            "elementos": acuerdo.elementos,
            "desacuerdos": len(acuerdo.desacuerdos),
            "D3.1": ind.resolucion(califs),
            "D3.2": ind.resolucion(califs, "imagen"),
        }
        veredicto = "cumple" if acuerdo.cumple else "NO cumple"
        print(
            f"Acuerdo entre evaluadores: κ = {acuerdo.kappa:.3f} sobre {acuerdo.elementos} "
            f"respuestas ({veredicto} κ ≥ {ind.UMBRAL_KAPPA})"
        )
        if validacion_juez.exists():
            kj = json.loads(validacion_juez.read_text("utf-8"))["juez_vs_consenso"]["kappa"]
            salida["kappa_juez_vs_consenso"] = kj
            print(f"Calificación del juez de IA; κ juez vs. consenso humano = {kj:.3f}")
        criterio = f"criterio ≥ {ind.CRITERIO_RESOLUCION_PCT:.0f} %"
        for clave in ("D3.1", "D3.2"):
            print(f"{clave}: {formato(salida[clave])}   {criterio}")
        if args.sin_vision:
            acuerdo_sin, califs_sin = evaluar_carpeta(args.sin_vision)
            imagen = {c.consulta_id for c in califs.values() if c.tipo == "imagen"}
            imagen_sin = {c.consulta_id for c in califs_sin.values() if c.tipo == "imagen"}
            if imagen != imagen_sin:
                raise ind.ErrorPlanilla(
                    ["D3.3 exige las mismas consultas con imagen en ambas corridas."]
                )
            d32_sin = ind.resolucion(califs_sin, "imagen")
            salida["sin_vision"] = {"kappa": acuerdo_sin.kappa, "D3.2": d32_sin}
            salida["D3.3"] = ind.ganancia_multimodal(salida["D3.2"], d32_sin)
            print(f"D3.2 sin visión: {formato(d32_sin)}   (κ = {acuerdo_sin.kappa:.3f})")
            print(f"D3.3: {formato(salida['D3.3'], ' pp')}   criterio > 0 pp")
    except ind.ErrorPlanilla as exc:
        print("No se pueden calcular los indicadores:", *exc.errores, sep="\n- ", file=sys.stderr)
        sys.exit(1)
    (args.carpeta / "indicadores_d3.json").write_text(
        json.dumps(salida, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"\nGuardado en {args.carpeta / 'indicadores_d3.json'}")


if __name__ == "__main__":
    main()
