"""Comprueba con el modelo real que la marca de derivación aparece solo cuando corresponde.

    uv run python -m scripts.probar_derivacion
    docker compose exec app python -m scripts.probar_derivacion      # en el servidor

Envía ocho mensajes de prueba (intención de compra, consultas sin dato, pedido de una persona y
consultas de preventa normales) con el catálogo ficticio de datos_demo/ y el prompt configurado,
y compara el motivo detectado con el esperado. No usa la base de datos ni la recuperación: el
modelo recibe todos los productos del catálogo de demostración. Cuesta unas pocas llamadas.
"""

import argparse
import time
from decimal import Decimal
from pathlib import Path

import yaml

from app.avisos.derivacion import extraer
from app.config import cargar_configuracion
from app.datos.modelos import Negocio, Politica, Producto, Variante
from app.motor.contexto import construir_instrucciones
from app.motor.fabrica import crear_proveedor
from app.motor.proveedor import Turno

CATALOGO = Path("datos_demo/tienda_ropa.yaml")
PRIMERA = "¿Tienen el polo básico negro en talla M?"
CASOS = [
    ("ninguna", [], PRIMERA),
    (
        "compra",
        [("cliente", PRIMERA), ("agente", "¡Sí! 😊 El polo básico negro en M está a S/ 35.00.")],
        "Ya, me lo llevo. ¿Cómo te pago?",
    ),
    ("compra", [], "Quiero 2 polos oversize negros talla L, ¿cómo hago el pedido?"),
    ("ninguna", [], "¿Hacen envíos a provincia?"),
    ("consulta", [], "¿El polo básico encoge si lo meto a la secadora?"),
    ("consulta", [], "Prefiero hablar con una persona, por favor"),
    ("ninguna", [], "Hola"),
    ("ninguna", [], "¿Cuánto cuesta el polo oversize?"),
]


def catalogo_demo() -> tuple[Negocio, list[Producto], list[Politica]]:
    demo = yaml.safe_load(CATALOGO.read_text(encoding="utf-8"))
    negocio = Negocio(id=1, nombre=demo["negocio"]["nombre"], tono=demo["negocio"]["tono"])
    productos = []
    for i, p in enumerate(demo["productos"], 1):
        producto = Producto(
            id=i,
            nombre=p["nombre"],
            categoria=p["categoria"],
            precio=Decimal(str(p["precio"])),
            descripcion=p["descripcion"],
            atributos=p.get("atributos", {}),
        )
        # [talla, color, stock] o [talla, color, stock, precio propio]
        producto.variantes = [
            Variante(
                talla=str(v[0]),
                color=v[1],
                stock=v[2],
                precio=Decimal(str(v[3])) if len(v) > 3 else None,
            )
            for v in p["variantes"]
        ]
        productos.append(producto)
    politicas = [Politica(tipo=t, texto=x) for t, x in demo["politicas"].items()]
    return negocio, productos, politicas


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--pausa", type=float, default=0, help="segundos entre llamadas")
    parser.add_argument(
        "--repeticiones", type=int, default=1, help="corridas completas (el arnés usa 5)"
    )
    args = parser.parse_args()

    config = cargar_configuracion()
    g = config.generacion
    sistema = construir_instrucciones(
        config.prompt_sistema, *catalogo_demo(), config.agente.tono_por_defecto
    )
    proveedor = crear_proveedor(g)
    print(f"Modelo {g.modelo} · prompt {config.agente.prompt_sistema} · huella {config.huella}")
    total = 0
    for n in range(1, args.repeticiones + 1):
        print(f"\nCorrida {n}")
        aciertos = 0
        for esperado, historial, texto in CASOS:
            turnos = [Turno(r, t) for r, t in historial] + [Turno("cliente", texto)]
            r = proveedor.generar(
                sistema,
                turnos,
                modelo=g.modelo,
                temperatura=g.temperatura,
                max_tokens_salida=g.max_tokens_salida,
            )
            limpio, derivacion = extraer(r.texto)
            obtenido = derivacion.motivo if derivacion else "ninguna"
            aciertos += obtenido == esperado
            marca = "OK " if obtenido == esperado else "MAL"
            print(f"[{marca}] esperado={esperado:8} obtenido={obtenido:8} | {texto}")
            print(f"      respuesta: {' '.join(limpio.split())[:150]}")
            if derivacion:
                print(f"      resumen:   {derivacion.resumen}")
            time.sleep(args.pausa)
        print(f"{aciertos}/{len(CASOS)} casos con el motivo esperado")
        total += aciertos
    casos = len(CASOS) * args.repeticiones
    print(f"\nTotal: {total}/{casos} ({100 * total / casos:.1f} %) en {args.repeticiones} corridas")


if __name__ == "__main__":
    main()
