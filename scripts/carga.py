"""Prueba de carga del PMV (D1.4) con costo por conversación (D1.5) y tiempos bajo carga.

    python -m scripts.carga CORPUS.csv [--url http://localhost:8000] [--negocio moda-demo]
        [--llegadas-hora λ --duracion-min W] [--minutos-atencion T] [--niveles 1 2 4]

Envía conversaciones simultáneas a la API de mensajes (canal "carga") con los escenarios y
niveles de `config/evaluacion.yaml`. Guarda `respuestas.csv` y `resumen.json` en
datos_locales/carga/<fecha>/. Con λ (conversaciones por hora en la hora pico) y W (duración
media en minutos) de M1/M2 compara D1.4 con la demanda pico L = λ·W; con el tiempo de atención
manual por conversación (M1) compara D1.5 con el costo de atenderla a mano.

Corre contra el nivel de pago de la API: en el nivel gratuito los límites de solicitudes por
minuto cortan la prueba en niveles bajos.
"""

import argparse
import asyncio
import csv
import json
import time
from datetime import UTC, datetime
from pathlib import Path

import httpx

from app.evaluacion import carga, costos
from app.evaluacion.corpus import ErrorCorpus, cargar_config_evaluacion, leer_corpus

COLUMNAS = (
    "escenario", "nivel", "conversacion", "turno", "consulta_id", "estado", "ms_cliente",
    "t_total_ms", "tokens_entrada", "tokens_salida", "costo_pen", "conversacion_id",
)  # fmt: skip


def escribir_respuestas(resultados: list[carga.ResultadoEscenario], ruta: Path) -> None:
    with ruta.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(COLUMNAS)
        for r in resultados:
            for n in r.niveles:
                for x in n.respuestas:
                    w.writerow(["" if getattr(x, c) is None else getattr(x, c) for c in COLUMNAS])


def _segundos(valor: float | None) -> str:
    return "—" if valor is None else f"{valor:.2f}"


async def correr(args, config) -> tuple[list[carga.ResultadoEscenario], float]:
    """Ejecuta los escenarios; devuelve sus resultados y la duración de la prueba en horas."""
    cfg = config.prueba_carga
    consultas = [c for c in leer_corpus(args.corpus) if c.negocio == args.negocio]
    if not consultas:
        raise SystemExit(f"El corpus no tiene consultas del negocio «{args.negocio}».")
    escenarios = [
        carga.Escenario(e.nombre, tuple(e.tipos) if e.tipos else None) for e in cfg.escenarios
    ]
    niveles = args.niveles or cfg.niveles
    previstas = carga.solicitudes_previstas(len(escenarios), niveles, cfg.mensajes_por_conversacion)
    print(
        f"Prueba de carga contra {args.url} · negocio {args.negocio} · niveles {niveles} · "
        f"hasta {previstas} mensajes · umbral {cfg.umbral_respuesta_s} s\n"
    )

    def al_terminar(nivel: carga.ResultadoNivel) -> None:
        r = carga.resumen_nivel(nivel)
        print(
            f"  nivel {nivel.nivel:>3}: {nivel.atendidas:>3}/{nivel.nivel} atendidas · "
            f"medio {_segundos(r['tiempo_medio_s'])} s · p95 {_segundos(r['tiempo_p95_s'])} s · "
            f"{r['estados']}",
            flush=True,
        )

    inicio = time.perf_counter()
    resultados = []
    limites = httpx.Limits(max_connections=max(niveles) + 4)
    async with httpx.AsyncClient(base_url=args.url, timeout=120, limits=limites) as http:
        for escenario in escenarios:
            print(f"Escenario {escenario.nombre}")
            resultado = await carga.ejecutar_escenario(
                http, args.negocio, consultas, escenario, niveles,
                cfg.mensajes_por_conversacion, cfg.umbral_respuesta_s, cfg.semilla,
                cfg.pausa_entre_niveles_s, al_terminar,
            )  # fmt: skip
            resultados.append(resultado)
            print(f"  → A = {resultado.capacidad} conversaciones simultáneas\n")
    return resultados, (time.perf_counter() - inicio) / 3600


def armar_resumen(args, config, resultados: list[carga.ResultadoEscenario], horas: float) -> dict:
    cfg_costos = config.costos
    atendidas = carga.conversaciones_atendidas(resultados)
    modelos = carga.costo_modelos(resultados)
    infra_mes = (
        args.infra_pen_mes if args.infra_pen_mes is not None else cfg_costos.infraestructura_pen_mes
    )
    infra = costos.costo_infraestructura(infra_mes, horas) if infra_mes is not None else None
    resumen = {
        "fecha": datetime.now(UTC).isoformat(timespec="seconds"),
        "url": args.url,
        "negocio": args.negocio,
        "corpus": str(args.corpus),
        "duracion_h": horas,
        "escenarios": {
            r.escenario.nombre: {
                "A": r.capacidad,
                "niveles": [carga.resumen_nivel(n) for n in r.niveles],
            }
            for r in resultados
        },
        "D1.4": carga.capacidad_d14(resultados),
        "conversaciones_atendidas": atendidas,
        "costo_modelos_pen": modelos,
        "costo_infraestructura_pen": infra,
        "D1.5": (
            costos.costo_por_conversacion(modelos, infra or 0.0, atendidas) if atendidas else None
        ),
        "D1.5_incluye_infraestructura": infra is not None,
    }
    if args.llegadas_hora is not None and args.duracion_min is not None:
        resumen["demanda_pico_L"] = costos.demanda_pico(args.llegadas_hora, args.duracion_min)
    if args.minutos_atencion is not None:
        resumen["costo_atencion_manual_pen"] = costos.costo_atencion_manual(
            cfg_costos.rmv_pen, cfg_costos.horas_semanales, args.minutos_atencion
        )
    return resumen


def imprimir(resumen: dict) -> None:
    por_escenario = ", ".join(f"{k} {v['A']}" for k, v in resumen["escenarios"].items())
    print(
        f"D1.4 capacidad: {resumen['D1.4']:.1f} conversaciones simultáneas "
        f"(A por escenario: {por_escenario})"
    )
    if "demanda_pico_L" in resumen:
        demanda = resumen["demanda_pico_L"]
        veredicto = "cumple" if resumen["D1.4"] >= demanda else "NO cumple"
        print(f"  demanda pico L = λ·W = {demanda:.2f} → {veredicto}")
    if resumen["D1.5"] is None:
        print("D1.5: ninguna conversación atendida")
        return
    nota = "" if resumen["D1.5_incluye_infraestructura"] else " (solo modelos: falta el servidor)"
    print(
        f"D1.5 costo por conversación: S/ {resumen['D1.5']:.4f}{nota} · "
        f"{resumen['conversaciones_atendidas']} conversaciones atendidas"
    )
    if "costo_atencion_manual_pen" in resumen:
        manual = resumen["costo_atencion_manual_pen"]
        veredicto = "cumple" if resumen["D1.5"] < manual else "NO cumple"
        print(f"  atención manual: S/ {manual:.4f} → {veredicto}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description=__doc__.splitlines()[0], formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("corpus", type=Path)
    parser.add_argument("--url", default="http://localhost:8000")
    parser.add_argument("--negocio", default="moda-demo")
    parser.add_argument("--niveles", type=int, nargs="*", help="reemplaza los de config/")
    parser.add_argument("--llegadas-hora", type=float, help="λ: conversaciones/hora en hora pico")
    parser.add_argument("--duracion-min", type=float, help="W: duración media (min)")
    parser.add_argument("--minutos-atencion", type=float, help="atención manual (min, M1)")
    parser.add_argument("--infra-pen-mes", type=float, help="costo mensual del servidor (S/)")
    parser.add_argument("--salida", type=Path, default=Path("datos_locales/carga"))
    args = parser.parse_args()
    try:
        config = cargar_config_evaluacion()
        resultados, horas = asyncio.run(correr(args, config))
    except ErrorCorpus as exc:
        raise SystemExit("El corpus tiene errores:\n- " + "\n- ".join(exc.errores)) from exc
    resumen = armar_resumen(args, config, resultados, horas)
    carpeta = args.salida / datetime.now(UTC).strftime("%Y%m%d-%H%M%S")
    carpeta.mkdir(parents=True, exist_ok=True)
    escribir_respuestas(resultados, carpeta / "respuestas.csv")
    (carpeta / "resumen.json").write_text(
        json.dumps(resumen, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    imprimir(resumen)
    print(f"\nResultados en {carpeta}")


if __name__ == "__main__":
    main()
