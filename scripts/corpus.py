"""Valida y particiona el corpus de consultas.

    uv run python -m scripts.corpus validar RUTA.csv [--catalogo]
    uv run python -m scripts.corpus particionar RUTA.csv [--salida RUTA_PARTICIONADA.csv]

`particionar` aplica la partición 20/80 estratificada de `config/evaluacion.yaml` y guarda, junto
al CSV de salida, un manifiesto `.particion.json` (semilla, fracción, fecha y huellas SHA-256 de
la entrada y la salida) para documentar y verificar la partición. No rehace una partición.
"""

import argparse
import json
import sys
from datetime import UTC, datetime
from pathlib import Path

from app.evaluacion.corpus import (
    ErrorCorpus,
    cargar_config_evaluacion,
    escribir_corpus,
    huella_archivo,
    leer_corpus,
    particionar,
    resumen,
    validar_contra_catalogo,
)


def imprimir_resumen(consultas) -> None:
    filas = resumen(consultas)
    total = filas["total"]["total"]
    print(f"{'tipo':<16}{'total':>7}{'%':>7}{'desarrollo':>12}{'evaluacion':>12}")
    for tipo, f in filas.items():
        porcentaje = 100 * f["total"] / total
        print(
            f"{tipo:<16}{f['total']:>7}{porcentaje:>6.1f}%{f['desarrollo']:>12}{f['evaluacion']:>12}"
        )


def validar(args) -> int:
    consultas = leer_corpus(args.ruta)
    print(f"{len(consultas)} consultas válidas.")
    imprimir_resumen(consultas)
    if args.catalogo:
        from scripts.comun import servicios

        sesiones, _, _ = servicios()
        with sesiones() as sesion:
            errores = validar_contra_catalogo(sesion, consultas)
        if errores:
            print("\nNo coinciden con el catálogo cargado en el PMV:", *errores, sep="\n- ")
            return 1
        print("\nNegocios y productos esperados coinciden con el catálogo del PMV.")
    return 0


def particionar_corpus(args) -> int:
    config = cargar_config_evaluacion().particion
    entrada = Path(args.ruta)
    salida = Path(args.salida or entrada.with_name(f"{entrada.stem}_particionado.csv"))
    if salida.exists():
        print(f"Ya existe {salida}: la partición no se rehace.", file=sys.stderr)
        return 1
    consultas = particionar(leer_corpus(entrada), config.fraccion_desarrollo, config.semilla)
    escribir_corpus(consultas, salida)
    manifiesto = {
        "entrada": entrada.name,
        "sha256_entrada": huella_archivo(entrada),
        "salida": salida.name,
        "sha256_salida": huella_archivo(salida),
        "fraccion_desarrollo": config.fraccion_desarrollo,
        "semilla": config.semilla,
        "estratificada_por": "tipo_consulta",
        "fecha": datetime.now(UTC).isoformat(timespec="seconds"),
        "conteos": resumen(consultas),
    }
    ruta_manifiesto = salida.with_suffix(".particion.json")
    ruta_manifiesto.write_text(json.dumps(manifiesto, ensure_ascii=False, indent=2), "utf-8")
    print(f"Partición guardada en {salida} (manifiesto: {ruta_manifiesto.name}).")
    imprimir_resumen(consultas)
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = parser.add_subparsers(dest="orden", required=True)
    p = sub.add_parser("validar", help="valida el formato (y, opcionalmente, el catálogo)")
    p.add_argument("ruta")
    p.add_argument("--catalogo", action="store_true", help="compara con la base del PMV")
    p.set_defaults(funcion=validar)
    p = sub.add_parser("particionar", help="partición 20/80 estratificada por tipo")
    p.add_argument("ruta")
    p.add_argument("--salida", help="CSV particionado (por defecto, <nombre>_particionado.csv)")
    p.set_defaults(funcion=particionar_corpus)
    args = parser.parse_args()
    try:
        sys.exit(args.funcion(args))
    except ErrorCorpus as exc:
        print("El corpus tiene errores:", *exc.errores, sep="\n- ", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
