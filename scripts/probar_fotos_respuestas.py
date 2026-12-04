"""Comprueba con el modelo real que las marcas de fotos y de catálogo aparecen cuando corresponde.

    uv run python -m scripts.probar_fotos_respuestas --repeticiones 5
    docker compose exec app python -m scripts.probar_fotos_respuestas      # en el servidor

Envía ocho mensajes de prueba (productos concretos, pedido de catálogo, consultas sin productos y
un seguimiento en el que las fotos ya se enviaron) con el catálogo ficticio de datos_demo/ y el
prompt configurado. Un caso es correcto si la marca de fotos aparece (o no) como se espera, con
códigos del catálogo, y si la marca de catálogo coincide. Como el motor, descarta las fotos ya
enviadas en la conversación antes de evaluar (se informa cuántas veces el modelo las repitió).
Revisa además que el texto para el cliente no lleve códigos [P…] ni enlaces. Igual que
probar_derivacion, no usa la base de datos ni la recuperación.
"""

import argparse
import re
import time

from app.avisos.derivacion import extraer as extraer_derivacion
from app.config import cargar_configuracion
from app.motor.contexto import construir_instrucciones
from app.motor.fabrica import crear_proveedor
from app.motor.marcas import extraer, marca_fotos, nuevas
from app.motor.proveedor import Turno
from scripts.probar_derivacion import catalogo_demo

POLO = 1  # «Polo básico cuello redondo», primer producto de datos_demo/tienda_ropa.yaml
# (fotos esperadas, catálogo esperado, historial, mensaje del cliente); fotos None: cualquiera
# de las dos respuestas es válida.
CASOS = [
    (True, False, [], "¿Tienen polos negros?"),
    (True, False, [], "Busco algo para una fiesta, ¿qué me recomiendas?"),
    (True, False, [], "¿Me mandas foto del polo oversize?"),
    (False, True, [], "¿Me pasas su catálogo?"),
    (None, True, [], "¿Qué otros modelos tienen? Quiero ver todo"),
    (False, False, [], "¿Hacen envíos a provincia?"),
    (False, False, [], "Hola"),
    # Seguimiento: puede mostrar un producto nuevo (p. ej., una alternativa con stock), pero el
    # cliente no vuelve a recibir la foto del polo.
    (
        None,
        False,
        [
            ("cliente", "¿Tienen polos negros?"),
            ("agente", "¡Sí! El polo básico cuello redondo en negro está a S/ 35.00.\n"
                       + marca_fotos([POLO])),
        ],
        "¿Y en talla L?",
    ),
]  # fmt: skip
FUGA = re.compile(r"\[P\d+\]|https?://|<<|>>")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--pausa", type=float, default=0, help="segundos entre llamadas")
    parser.add_argument(
        "--repeticiones", type=int, default=1, help="corridas completas (el arnés usa 5)"
    )
    args = parser.parse_args()

    config = cargar_configuracion()
    g = config.generacion
    negocio, productos, politicas = catalogo_demo()
    validos = {p.id for p in productos}
    sistema = construir_instrucciones(
        config.prompt_sistema, negocio, productos, politicas, config.agente.tono_por_defecto
    )
    proveedor = crear_proveedor(g)
    print(f"Modelo {g.modelo} · prompt {config.agente.prompt_sistema} · huella {config.huella}")
    total = repetidas = 0
    for n in range(1, args.repeticiones + 1):
        print(f"\nCorrida {n}")
        aciertos = 0
        for fotos_esperadas, catalogo_esperado, historial, texto in CASOS:
            turnos = [Turno(r, t) for r, t in historial] + [Turno("cliente", texto)]
            r = proveedor.generar(
                sistema,
                turnos,
                modelo=g.modelo,
                temperatura=g.temperatura,
                max_tokens_salida=g.max_tokens_salida,
            )
            limpio, _ = extraer_derivacion(r.texto)
            limpio, marcas = extraer(limpio)
            enviadas = {POLO} if historial else set()
            fotos = nuevas(marcas.fotos, enviadas)
            repetidas += len(marcas.fotos) - len(fotos)
            ok = (
                (fotos_esperadas is None or bool(fotos) == fotos_esperadas)
                and marcas.catalogo == catalogo_esperado
                and set(fotos) <= validos
                and not FUGA.search(limpio)
            )
            aciertos += ok
            print(
                f"[{'OK ' if ok else 'MAL'}] marcadas={list(marcas.fotos)} enviadas={list(fotos)} "
                f"catálogo={marcas.catalogo} | {texto}"
            )
            print(f"      respuesta: {' '.join(limpio.split())[:150]}")
            time.sleep(args.pausa)
        print(f"{aciertos}/{len(CASOS)} casos correctos")
        total += aciertos
    casos = len(CASOS) * args.repeticiones
    print(f"\nTotal: {total}/{casos} ({100 * total / casos:.1f} %) en {args.repeticiones} corridas")
    print(f"Fotos ya enviadas que el modelo volvió a marcar (el motor las descarta): {repetidas}")


if __name__ == "__main__":
    main()
