"""Calificación con juez de IA validado contra evaluadores humanos (decisión A4).

    # 1. Lote ciego con las respuestas de una o varias corridas del arnés:
    python -m scripts.juez preparar seleccion datos_locales/evaluaciones/<carpeta> [...]
    # 2. El juez llena correcta / observacion / justificacion en datos_locales/juez/<lote>/lote.csv
    # 3. Muestra para los evaluadores humanos (cada uno llena su copia sin ver la otra):
    python -m scripts.juez muestra seleccion
    # 4. Acuerdo y, si cumple, planillas finales en cada carpeta (calificacion_juez_ia.csv).
    #    Si no existe muestra_evaluador2.csv, valida contra un solo evaluador humano.
    python -m scripts.juez validar seleccion
    # 5. Lote de la evaluación final, calificado por el mismo juez con los mismos criterios:
    #    reutiliza la validación con humanos del lote de selección.
    python -m scripts.juez aplicar final --validacion-de seleccion

Luego `python -m scripts.indicadores <carpeta>` usa calificacion_juez_ia.csv si existe.
"""

import argparse
import json
import sys
from datetime import UTC, datetime
from pathlib import Path

from app.evaluacion import indicadores as ind
from app.evaluacion import juez
from app.evaluacion.arnes import COLUMNAS_PLANILLA
from app.evaluacion.corpus import cargar_config_evaluacion

DIR_LOTES = Path("datos_locales/juez")
PLANILLA_JUEZ = "calificacion_juez_ia.csv"
VALIDACION = "validacion_juez.json"


def _config():
    config = cargar_config_evaluacion().juez
    if config is None:
        raise SystemExit("Falta la sección «juez» en config/evaluacion.yaml.")
    return config


def preparar(args) -> None:
    config = _config()
    destino = DIR_LOTES / args.lote
    if (destino / "lote.csv").exists():
        raise SystemExit(f"El lote ya existe: {destino / 'lote.csv'} (no se rehace).")
    destino.mkdir(parents=True, exist_ok=True)
    lote, mapa = juez.preparar_lote(args.carpetas, config.semilla, args.imagenes.resolve())
    juez.escribir_csv(destino / "lote.csv", juez.COLUMNAS_LOTE, lote)
    (destino / "mapa.json").write_text(json.dumps(mapa, ensure_ascii=False, indent=1), "utf-8")
    meta = {
        "modelo": config.modelo,
        "nombre_modelo": config.nombre_modelo,
        "criterios": config.criterios,
        "semilla": config.semilla,
        "carpetas": [str(c) for c in args.carpetas],
        "fecha": datetime.now(UTC).strftime("%Y-%m-%d %H:%M UTC"),
        "filas": len(lote),
    }
    (destino / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), "utf-8")
    respuestas = sum(len(v) for v in mapa.values())
    print(f"{destino / 'lote.csv'}: {len(lote)} filas únicas de {respuestas} respuestas.")


def muestra(args) -> None:
    config = _config()
    destino = DIR_LOTES / args.lote
    lote = juez.leer_csv(destino / "lote.csv")
    elegidas = juez.muestra_humana(lote, args.n or config.muestra_humana, config.semilla)
    for i in (1, 2):
        ruta = destino / f"muestra_evaluador{i}.csv"
        if ruta.exists():
            raise SystemExit(f"La muestra ya existe: {ruta} (no se rehace).")
        filas = [{**f, "correcta": "", "observacion": ""} for f in elegidas]
        juez.escribir_csv(ruta, juez.COLUMNAS_MUESTRA, filas)
    print(f"Muestra de {len(elegidas)} filas en {destino}/muestra_evaluador1.csv y 2.")


def validar(args) -> None:
    config = _config()
    destino = DIR_LOTES / args.lote
    lote = juez.leer_csv(destino / "lote.csv")
    e1 = juez.leer_csv(destino / "muestra_evaluador1.csv")
    ruta_e2 = destino / "muestra_evaluador2.csv"
    e2 = juez.leer_csv(ruta_e2) if ruta_e2.exists() else None
    ruta_consenso = destino / "consenso_muestra.csv"
    consenso = juez.leer_csv(ruta_consenso) if ruta_consenso.exists() else None
    try:
        validacion, consenso_humano = juez.validar(lote, e1, e2, consenso, config.kappa_minimo)
    except ind.ErrorPlanilla as exc:
        raise SystemExit("No se puede validar:\n- " + "\n- ".join(exc.errores)) from exc
    h = validacion.humanos
    if h is None:
        print("Un solo evaluador humano: no hay κ entre humanos (limitación declarada).")
    else:
        print(f"κ entre evaluadores humanos: {h.kappa:.3f} ({h.elementos} filas, "
              f"{len(h.desacuerdos)} desacuerdos)")  # fmt: skip
    if consenso_humano is None:
        por_clave = {f["clave"]: f for f in e1}
        filas = [{**por_clave[c], "correcta": "", "observacion": ""} for c in h.desacuerdos]
        juez.escribir_csv(destino / "desacuerdos_muestra.csv", juez.COLUMNAS_MUESTRA, filas)
        raise SystemExit(
            f"Resuelvan los desacuerdos por consenso en {destino}/"
            "desacuerdos_muestra.csv y guárdenlo como consenso_muestra.csv."
        )
    j = validacion.juez
    print(f"κ entre el juez y la calificación humana: {j.kappa:.3f} "
          f"({j.elementos} filas, {len(j.desacuerdos)} desacuerdos)")  # fmt: skip
    resultado = {**validacion.como_dict(), "lote": str(destino),
                 **json.loads((destino / "meta.json").read_text("utf-8"))}  # fmt: skip
    (destino / "validacion.json").write_text(json.dumps(resultado, ensure_ascii=False, indent=2),
                                             "utf-8")  # fmt: skip
    if not validacion.cumple:
        raise SystemExit(f"No cumple κ ≥ {config.kappa_minimo}: la calificación del juez no se "
                         "usa; califiquen las planillas a mano.")  # fmt: skip
    mapa = json.loads((destino / "mapa.json").read_text("utf-8"))
    for carpeta, filas in juez.planillas_finales(lote, mapa, consenso_humano).items():
        juez.escribir_csv(Path(carpeta) / PLANILLA_JUEZ, COLUMNAS_PLANILLA, filas)
        (Path(carpeta) / VALIDACION).write_text(
            json.dumps(resultado, ensure_ascii=False, indent=2), "utf-8"
        )
        print(f"  {Path(carpeta) / PLANILLA_JUEZ}")


def aplicar(args) -> None:
    """Planillas finales con la validación de otro lote (mismo juez y mismos criterios)."""
    destino, origen = DIR_LOTES / args.lote, DIR_LOTES / args.validacion_de
    validacion = json.loads((origen / "validacion.json").read_text("utf-8"))
    meta = json.loads((destino / "meta.json").read_text("utf-8"))
    if not validacion.get("cumple"):
        raise SystemExit(f"La validación de {origen} no cumple κ ≥ {validacion['kappa_minimo']}.")
    distintos = [c for c in ("modelo", "criterios") if validacion.get(c) != meta.get(c)]
    if distintos:
        raise SystemExit(f"El lote {destino} no usa el mismo juez que {origen}: {distintos}.")
    lote = juez.leer_csv(destino / "lote.csv")
    mapa = json.loads((destino / "mapa.json").read_text("utf-8"))
    try:
        planillas = juez.planillas_sin_muestra(lote, mapa)
    except ind.ErrorPlanilla as exc:
        raise SystemExit("No se puede aplicar:\n- " + "\n- ".join(exc.errores[:20])) from exc
    resultado = {**validacion, "validacion_de": str(origen), "aplicada_a": str(destino),
                 "meta_lote": meta}  # fmt: skip
    (destino / "validacion.json").write_text(json.dumps(resultado, ensure_ascii=False, indent=2),
                                             "utf-8")  # fmt: skip
    print(f"Validación reutilizada de {origen}: κ juez–humano "
          f"{validacion['juez_vs_consenso']['kappa']:.3f}")  # fmt: skip
    for carpeta, filas in planillas.items():
        juez.escribir_csv(Path(carpeta) / PLANILLA_JUEZ, COLUMNAS_PLANILLA, filas)
        (Path(carpeta) / VALIDACION).write_text(
            json.dumps(resultado, ensure_ascii=False, indent=2), "utf-8"
        )
        print(f"  {Path(carpeta) / PLANILLA_JUEZ}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="orden", required=True)
    p = sub.add_parser("preparar", help="lote ciego con las respuestas de las corridas")
    p.add_argument("lote", help="nombre del lote (carpeta en datos_locales/juez/)")
    p.add_argument("carpetas", nargs="+", type=Path)
    p.add_argument("--imagenes", type=Path, default=Path("datos_locales/corpus"),
                   help="carpeta base de ruta_imagen")  # fmt: skip
    p.set_defaults(funcion=preparar)
    p = sub.add_parser("muestra", help="muestra para los dos evaluadores humanos")
    p.add_argument("lote")
    p.add_argument("--n", type=int, help="por defecto, juez.muestra_humana")
    p.set_defaults(funcion=muestra)
    p = sub.add_parser("validar", help="acuerdo y planillas finales")
    p.add_argument("lote")
    p.set_defaults(funcion=validar)
    p = sub.add_parser("aplicar", help="planillas finales con la validación de otro lote")
    p.add_argument("lote")
    p.add_argument("--validacion-de", required=True, help="lote ya validado con humanos")
    p.set_defaults(funcion=aplicar)
    args = parser.parse_args()
    try:
        args.funcion(args)
    except FileNotFoundError as exc:
        print(f"Falta un archivo: {exc.filename}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
