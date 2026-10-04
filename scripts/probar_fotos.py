"""Pasa las fotos de prueba por el agente y muestra qué productos encontró y qué respondió.

    uv run python -m scripts.probar_fotos                      # configuración actual
    uv run python -m scripts.probar_fotos --estrategia clip    # comparar estrategias
    uv run python -m scripts.probar_fotos --sin-vision         # línea base solo texto (D3.3)
    uv run python -m scripts.probar_fotos --pausa 8 --archivos 8.jpg 9.jpg

En el nivel gratuito de la API, usar --pausa para no superar el límite de solicitudes por
minuto (cada consulta con foto hace dos llamadas: análisis de la imagen y respuesta).

No reemplaza al arnés de evaluación (sprint 4): es una prueba rápida durante el desarrollo.
Las respuestas quedan en registro_respuesta con canal "prueba".
"""

import argparse
import csv
import time
from pathlib import Path

from sqlalchemy import select

from app.config import cargar_configuracion
from app.datos.db import crear_fabrica_sesiones, crear_motor
from app.datos.modelos import Negocio, Producto
from app.motor.fabrica import crear_proveedor
from app.motor.servicio import MotorConversacional
from app.recuperacion.codificadores import crear_codificador
from app.recuperacion.vectorial import RecuperadorVectorial
from app.vision.analizador import AnalizadorLLM
from app.vision.codificadores import crear_codificador_imagen
from app.vision.servicio import ComponenteVision

RAIZ = Path(__file__).resolve().parent.parent


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--carpeta", type=Path, default=RAIZ / "datos_demo" / "consultas_imagen")
    parser.add_argument("--negocio", default="moda-demo")
    parser.add_argument("--estrategia", choices=["clip", "descripcion", "fusion"])
    parser.add_argument("--sin-vision", action="store_true")
    parser.add_argument("--pausa", type=float, default=0, help="segundos entre consultas")
    parser.add_argument("--archivos", nargs="*", help="solo estas fotos (p. ej., 8.jpg 9.jpg)")
    args = parser.parse_args()

    config = cargar_configuracion()
    cambios = {}
    if args.estrategia:
        cambios["estrategia"] = args.estrategia
    if args.sin_vision:
        cambios["habilitada"] = False
    config = config.model_copy(update={"vision": config.vision.model_copy(update=cambios)})

    sesiones = crear_fabrica_sesiones(crear_motor())
    proveedor = crear_proveedor(config.generacion)
    codificador = crear_codificador(config.recuperacion.modelo_embeddings_texto)
    codificador_imagen = crear_codificador_imagen(config.vision.modelo_embeddings_imagen)
    # Como la aplicación: los modelos se cargan antes de medir la primera consulta.
    codificador.precargar()
    codificador_imagen.precargar()
    motor = MotorConversacional(
        config,
        proveedor,
        sesiones,
        RecuperadorVectorial(codificador),
        ComponenteVision(config.vision, AnalizadorLLM(config, proveedor), codificador_imagen),
    )
    with sesiones() as s:
        negocio = s.scalar(select(Negocio).where(Negocio.slug == args.negocio))
        if negocio is None:
            raise SystemExit(f"No existe el negocio «{args.negocio}»: ejecuta scripts.cargar_demo")
        nombres = dict(s.execute(select(Producto.id, Producto.nombre)).all())

    modo = "sin visión" if args.sin_vision else f"visión {config.vision.estrategia}"
    print(f"== {modo} · {config.generacion.modelo} · huella {config.huella[:10]} ==\n")
    with open(args.carpeta / "consultas.csv", encoding="utf-8") as f:
        filas = [r for r in csv.DictReader(f) if not args.archivos or r["archivo"] in args.archivos]
        for i, fila in enumerate(filas):
            if i and args.pausa:
                time.sleep(args.pausa)
            imagen = (args.carpeta / fila["archivo"]).read_bytes()
            r = motor.responder(negocio.id, fila.get("texto", ""), "prueba", imagen=imagen)
            reg = r.registro
            top = [nombres.get(x["ref_id"], "?") for x in reg.fragmentos_recuperados[:3]]
            print(f"[{fila['archivo']}] esperado: {fila['producto_esperado']}")
            print(f"  encontrados: {' | '.join(top) or '—'}")
            if reg.vision_detalle and reg.vision_detalle.get("descripcion"):
                print(f"  descripción: {reg.vision_detalle['descripcion'][:120]}")
            print(f"  respuesta: {' '.join(r.texto.split())[:220]}")
            print(
                f"  {reg.t_total_ms / 1000:.2f} s (imagen "
                f"{(reg.t_imagen_ms or 0) / 1000:.2f} s) · S/ {reg.costo_pen:.5f}\n"
            )


if __name__ == "__main__":
    main()
