"""Ejecuta un subconjunto del corpus en el PMV y guarda resultados, resumen y planillas.

    # Selección con el subconjunto de desarrollo (todas las variantes o solo algunas):
    python -m scripts.evaluar CORPUS.csv --variantes config/variantes_seleccion.yaml
    python -m scripts.evaluar CORPUS.csv --variantes config/variantes_seleccion.yaml \\
        --solo flash-lite-fusion flash-lite-clip --repeticiones 1 --pausa 8

    # Evaluación final (una sola vez, con la configuración de config/):
    python -m scripts.evaluar CORPUS.csv --particion evaluacion --evaluacion-final
    # D3.3: solo las consultas con imagen y la visión desactivada (el texto no cambia sin visión):
    python -m scripts.evaluar CORPUS.csv --particion evaluacion --evaluacion-final --sin-vision \\
        --solo-tipo imagen

Por cada variante crea una carpeta en --salida con `ejecuciones.csv`, `resumen.json` y dos
planillas de calificación (una por evaluador). Las respuestas quedan en registro_respuesta con
canal "evaluacion". En el nivel gratuito de la API, usar --pausa.
"""

import argparse
import json
import sys
import time
from datetime import UTC, datetime
from pathlib import Path

import yaml

from app.config import cargar_configuracion
from app.datos.db import crear_fabrica_sesiones, crear_motor
from app.evaluacion import arnes
from app.evaluacion.corpus import (
    TIPOS,
    ErrorCorpus,
    cargar_config_evaluacion,
    huella_archivo,
    leer_corpus,
)
from app.motor.fabrica import crear_proveedor
from app.motor.proveedor import ErrorProveedor
from app.motor.servicio import MotorConversacional
from app.recuperacion.codificadores import crear_codificador
from app.recuperacion.vectorial import RecuperadorVectorial
from app.vision.analizador import AnalizadorLLM
from app.vision.codificadores import crear_codificador_imagen
from app.vision.servicio import ComponenteVision


def leer_variantes(ruta: Path | None, solo: list[str] | None) -> list[dict]:
    if ruta is None:
        return [{"nombre": "config", "cambios": {}}]
    variantes = yaml.safe_load(Path(ruta).read_text(encoding="utf-8"))["variantes"]
    if solo:
        desconocidas = set(solo) - {v["nombre"] for v in variantes}
        if desconocidas:
            raise SystemExit(f"Variantes desconocidas: {', '.join(sorted(desconocidas))}")
        variantes = [v for v in variantes if v["nombre"] in solo]
    return variantes


def marca_evaluacion_final(salida: Path, corpus: Path, sin_vision: bool) -> Path:
    """Archivo que registra que la evaluación final ya se corrió con este corpus."""
    modo = "sin_vision" if sin_vision else "con_vision"
    return salida / f"evaluacion_final_{huella_archivo(corpus)[:16]}_{modo}.json"


class Codificadores:
    """Carga cada modelo de embeddings una sola vez aunque varias variantes lo usen."""

    def __init__(self) -> None:
        self._texto, self._imagen = {}, {}

    def texto(self, nombre: str):
        if nombre not in self._texto:
            self._texto[nombre] = crear_codificador(nombre)
            self._texto[nombre].precargar()
        return self._texto[nombre]

    def imagen(self, nombre: str):
        if nombre not in self._imagen:
            self._imagen[nombre] = crear_codificador_imagen(nombre)
            self._imagen[nombre].precargar()
        return self._imagen[nombre]


def construir_motor(config, sesiones, codificadores: Codificadores) -> MotorConversacional:
    proveedor = crear_proveedor(config.generacion)
    codificador_imagen = codificadores.imagen(config.vision.modelo_embeddings_imagen)
    return MotorConversacional(
        config,
        proveedor,
        sesiones,
        RecuperadorVectorial(codificadores.texto(config.recuperacion.modelo_embeddings_texto)),
        ComponenteVision(config.vision, AnalizadorLLM(config, proveedor), codificador_imagen),
    )


def formato(valor, decimales=2, sufijo=""):
    return "—" if valor is None else f"{valor:.{decimales}f}{sufijo}"


def main() -> None:
    parser = argparse.ArgumentParser(
        description=__doc__.splitlines()[0], formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("corpus", type=Path, help="CSV particionado")
    parser.add_argument("--particion", choices=["desarrollo", "evaluacion"], default="desarrollo")
    parser.add_argument("--variantes", type=Path, help="YAML con configuraciones a comparar")
    parser.add_argument("--solo", nargs="*", help="nombres de variantes a ejecutar")
    parser.add_argument("--repeticiones", type=int, help="por defecto, config/evaluacion.yaml")
    parser.add_argument("--sin-vision", action="store_true", help="visión desactivada (D3.3)")
    parser.add_argument(
        "--solo-tipo",
        choices=TIPOS,
        help="solo las consultas de ese tipo (p. ej., imagen en la corrida sin visión de D3.3)",
    )
    parser.add_argument("--pausa", type=float, default=0, help="segundos entre consultas")
    parser.add_argument("--salida", type=Path, default=Path("datos_locales/evaluaciones"))
    parser.add_argument(
        "--evaluacion-final",
        action="store_true",
        help="confirma la corrida única sobre el subconjunto de evaluación",
    )
    args = parser.parse_args()

    try:
        consultas = [c for c in leer_corpus(args.corpus) if c.particion == args.particion]
    except ErrorCorpus as exc:
        raise SystemExit("El corpus tiene errores:\n- " + "\n- ".join(exc.errores)) from exc
    if args.solo_tipo:
        consultas = [c for c in consultas if c.tipo == args.solo_tipo]
    if not consultas:
        raise SystemExit(f"No hay consultas de {args.particion}: ¿particionaste el corpus?")

    marca = None
    if args.particion == "evaluacion":
        # Protocolo: el subconjunto de evaluación se ejecuta una sola vez, con la versión final.
        if not args.evaluacion_final or args.variantes:
            raise SystemExit(
                "El subconjunto de evaluación se ejecuta una sola vez, con la configuración final "
                "de config/ (sin --variantes) y la opción --evaluacion-final."
            )
        marca = marca_evaluacion_final(args.salida, args.corpus, args.sin_vision)
        if marca.exists():
            raise SystemExit(f"La evaluación final ya se ejecutó: {marca}")

    repeticiones = args.repeticiones or cargar_config_evaluacion().repeticiones
    base = cargar_configuracion()
    variantes = leer_variantes(args.variantes, args.solo)
    sesiones = crear_fabrica_sesiones(crear_motor())
    codificadores = Codificadores()
    fecha = datetime.now(UTC).strftime("%Y%m%d-%H%M%S")
    pausa = (lambda: time.sleep(args.pausa)) if args.pausa else None
    comparacion = []

    for variante in variantes:
        cambios = dict(variante.get("cambios") or {})
        if args.sin_vision:
            cambios["vision"] = {**cambios.get("vision", {}), "habilitada": False}
        config = arnes.aplicar_variante(base, cambios)
        nombre = variante["nombre"] + ("-sin-vision" if args.sin_vision else "")
        try:
            motor = construir_motor(config, sesiones, codificadores)
        except ErrorProveedor as exc:
            # Por ejemplo, falta la clave de OpenAI: se omite la variante y se sigue.
            print(f"\n== {nombre}: se omite ({exc}) ==")
            continue
        print(f"\n== {nombre} · {config.generacion.modelo} · visión "
              f"{config.vision.estrategia if config.vision.habilitada else 'desactivada'} · "
              f"huella {config.huella[:10]} ==")  # fmt: skip

        def avance(i, total, e):
            estado = "ok" if e.resultado == "ok" else f"ERROR {e.detalle_error or ''}"[:80]
            print(f"  [{i}/{total}] {e.consulta.id} r{e.repeticion} "
                  f"{e.t_total_ms / 1000:.2f} s {estado}", flush=True)  # fmt: skip

        ejecuciones = arnes.ejecutar(motor, sesiones, consultas, repeticiones, avance, pausa)
        resumen = arnes.resumir(ejecuciones)
        carpeta = args.salida / f"{fecha}_{args.particion}_{nombre}"
        carpeta.mkdir(parents=True, exist_ok=True)
        arnes.exportar_ejecuciones(ejecuciones, carpeta / "ejecuciones.csv")
        for evaluador in (1, 2):
            arnes.exportar_planilla(ejecuciones, carpeta / f"calificacion_evaluador{evaluador}.csv")
        metadatos = {
            "variante": nombre,
            "cambios": cambios,
            "huella_config": config.huella,
            "modelo": config.generacion.modelo,
            "version_modelo": config.generacion.version,
            "temperatura": config.generacion.temperatura,
            "vision": config.vision.model_dump(),
            "corpus": str(args.corpus),
            "sha256_corpus": huella_archivo(args.corpus),
            "particion": args.particion,
            "repeticiones": repeticiones,
            "fecha": fecha,
            "resumen": resumen,
        }
        (carpeta / "resumen.json").write_text(
            json.dumps(metadatos, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        comparacion.append((nombre, resumen["total"], carpeta))

    if marca and comparacion:
        marca.parent.mkdir(parents=True, exist_ok=True)
        marca.write_text(json.dumps({"fecha": fecha, "carpeta": str(comparacion[0][2])}), "utf-8")

    print(f"\n{'variante':<28}{'acierto rec.':>14}{'tiempo medio':>14}{'costo medio':>14}"
          f"{'errores':>9}")  # fmt: skip
    for nombre, total, _ in comparacion:
        acierto = total["acierto_recuperacion_pct"]
        print(
            f"{nombre:<28}"
            f"{formato(acierto['media'], 1, '%'):>8} ±{formato(acierto['de'], 1):>4}"
            f"{formato(total['tiempo_s']['media'], 2, ' s'):>14}"
            f"{'S/ ' + formato(total['costo_pen']['media'], 5):>14}"
            f"{total['errores']:>9}"
        )
    print(f"\nResultados en {args.salida}")
    sys.exit(0)


if __name__ == "__main__":
    main()
