"""Simula actividad de clientes en un negocio de demostración, para mostrar la solución BI.

    docker compose exec app python -m scripts.simular_actividad --negocio moda-demo
    docker compose exec app python -m scripts.simular_actividad --negocio moda-demo --borrar

Cada conversación pasa por el motor real (cuesta unos céntimos de API), con mensajes armados a
partir del catálogo del negocio: preventa, precios, recomendaciones, fotos de referencia, pedidos
del catálogo, consultas sin dato, productos que el negocio no vende e intenciones de compra.
Después reparte las fechas en los últimos días (más actividad de jueves a sábado por la noche,
como contaron los dueños de M1), simula que el dueño atiende parte de los avisos (vendida o no) y
registra clics en los enlaces de WhatsApp.

Todo queda marcado para poder borrarlo: las conversaciones llevan `ref_externa` «simulacion-…»
y las fechas simuladas, cero microsegundos. `--borrar` elimina esas conversaciones con sus
mensajes, métricas, avisos y clics. Los avisos no se envían al Telegram del dueño. No usar con
negocios reales ni con datos de la evaluación de la tesis.
"""

import argparse
import os
import random
import time
from datetime import UTC, datetime, timedelta, timezone
from pathlib import Path

from sqlalchemy import delete, select

from app.avisos.servicio import ServicioAvisos
from app.config import cargar_configuracion
from app.datos.db import crear_fabrica_sesiones, crear_motor
from app.datos.modelos import (
    Aviso,
    ClicWhatsapp,
    Conversacion,
    Mensaje,
    Negocio,
    Producto,
    RegistroRespuesta,
)
from app.motor.fabrica import crear_proveedor
from app.motor.servicio import MotorConversacional
from app.recuperacion.codificadores import crear_codificador
from app.recuperacion.vectorial import RecuperadorVectorial
from app.vision.analizador import AnalizadorLLM
from app.vision.codificadores import crear_codificador_imagen
from app.vision.servicio import ComponenteVision

PREFIJO = "simulacion-"
LIMA = timezone(timedelta(hours=-5))
FOTOS = Path(__file__).resolve().parent.parent / "datos_demo" / "consultas_imagen"
# Lunes a domingo y horas de Lima: más consultas de jueves a sábado por la noche (M1).
PESO_DIA = [0.9, 0.9, 1.0, 1.4, 1.6, 1.7, 1.1]
PESO_HORA = [
    0.6,
    0.3,
    0.1,
    0.1,
    0.1,
    0.1,
    0.1,
    0.2,
    0.6,
    0.7,
    0.8,
    0.9,
    1.0,
    1.0,
    0.9,
    0.8,
    0.8,
    0.9,
    1.3,
    1.5,
    1.6,
    1.8,
    1.6,
    1.0,
]
OCASIONES = ["una fiesta", "el trabajo", "salir el fin de semana", "hacer deporte", "el verano"]
SIN_DATO = [
    "¿Hacen envíos a Iquitos por avión?",
    "¿Puedo pagar con tarjeta de crédito en cuotas?",
    "¿Tienen tienda física para probarme la ropa?",
    "¿La tela encoge si la lavo con agua caliente?",
]
NO_VENDIDOS = [
    "¿Venden vestidos de novia?",
    "¿Tienen mochilas escolares?",
    "¿Tienen ropa para bebé?",
    "¿Venden lentes de sol?",
    "¿Tienen ternos para hombre?",
    "¿Tienen botas de cuero?",
]
ESCENARIOS = {  # nombre: peso
    "preventa": 24,
    "precio": 10,
    "recomendacion": 12,
    "foto": 12,
    "catalogo": 8,
    "compra": 20,
    "sin_dato": 6,
    "no_vendido": 8,
}


class NotificadorSilencioso:
    """Los avisos simulados no llegan al dueño, pero quedan como enviados."""

    nombre = "simulacion"

    def enviar(self, destino: str, texto: str) -> None:
        pass

    def enlace_vinculo(self, codigo: str) -> None:
        return None


def construir_motor(config, sesiones, falso: bool) -> MotorConversacional:
    if falso:  # comprobación local sin red ni costo
        from app.motor.falso import ProveedorFalso
        from app.recuperacion.codificadores import CodificadorFalso
        from app.vision.codificadores import CodificadorImagenFalso

        proveedor, texto, imagen = ProveedorFalso(), CodificadorFalso(), CodificadorImagenFalso()
    else:
        proveedor = crear_proveedor(config.generacion)
        texto = crear_codificador(config.recuperacion.modelo_embeddings_texto)
        imagen = crear_codificador_imagen(config.vision.modelo_embeddings_imagen)
        texto.precargar()
        imagen.precargar()
    url = os.environ.get("VENDE_URL_PUBLICA") or None
    avisos = ServicioAvisos.en_el_acto(
        config.agente.derivacion, sesiones, notificador=NotificadorSilencioso(), url_publica=url
    )
    return MotorConversacional(
        config,
        proveedor,
        sesiones,
        RecuperadorVectorial(texto),
        ComponenteVision(config.vision, AnalizadorLLM(config, proveedor), imagen),
        avisos=avisos,
        url_publica=url,
    )


def mensajes(escenario: str, productos: list[Producto], rnd: random.Random) -> list[tuple]:
    """Mensajes del cliente (texto, foto) de una conversación."""
    p = rnd.choice(productos)
    tallas = [v.talla for v in p.variantes if v.talla and v.stock > 0] or ["M"]
    nombre = p.nombre.lower()
    if escenario == "preventa":
        lista = [(f"Hola, ¿tienen {nombre}?", None)]
        if rnd.random() < 0.6:
            lista.append((f"¿Y en talla {rnd.choice(tallas)}?", None))
        return lista
    if escenario == "precio":
        return [(f"¿Cuánto cuesta {nombre}?", None)]
    if escenario == "recomendacion":
        return [(f"Busco algo para {rnd.choice(OCASIONES)}, ¿qué me recomiendas?", None)]
    if escenario == "foto":
        foto = rnd.choice(sorted(FOTOS.glob("*.jpg")))
        return [("¿Tienen algo así?", foto.read_bytes())]
    if escenario == "catalogo":
        return [("Hola, ¿me pasas su catálogo?", None)]
    if escenario == "compra":
        return [
            (f"Hola, ¿tienen {nombre} en talla {rnd.choice(tallas)}?", None),
            ("Ya, lo quiero. ¿Cómo te pago?", None),
        ]
    if escenario == "sin_dato":
        return [(rnd.choice(SIN_DATO), None)]
    return [(rnd.choice(NO_VENDIDOS), None)]


def momento(rnd: random.Random, dias: int, ahora: datetime) -> datetime:
    """Fecha simulada en los últimos `dias`, con la forma de la demanda de M1 (hora de Lima)."""
    hoy = ahora.astimezone(LIMA).replace(hour=0, minute=0, second=0, microsecond=0)
    fechas = [hoy - timedelta(days=d) for d in range(dias)]
    fecha = rnd.choices(fechas, weights=[PESO_DIA[f.weekday()] for f in fechas])[0]
    hora = rnd.choices(range(24), weights=PESO_HORA)[0]
    t = fecha + timedelta(hours=hora, minutes=rnd.randrange(60), seconds=rnd.randrange(60))
    return min(t, ahora - timedelta(minutes=5)).astimezone(UTC).replace(microsecond=0)


def fechar(sesiones, conversacion_id: str, t0: datetime, n: int, rnd: random.Random) -> list:
    """Reparte las fechas de la conversación desde t0; devuelve los avisos de la conversación."""
    with sesiones() as s:
        conv = s.get(Conversacion, conversacion_id)
        conv.creada_en = t0
        conv.ref_externa = f"{PREFIJO}{n:04d}"
        t = t0
        por_mensaje = {}
        for m in s.scalars(
            select(Mensaje).where(Mensaje.conversacion_id == conversacion_id).order_by(Mensaje.id)
        ):
            t += timedelta(seconds=rnd.randint(20, 150) if m.rol == "cliente" else 3)
            m.creado_en = t
            por_mensaje[m.id] = t
        for r in s.scalars(
            select(RegistroRespuesta).where(RegistroRespuesta.conversacion_id == conversacion_id)
        ):
            r.creado_en = por_mensaje.get(r.mensaje_agente_id, t)
        avisos = s.scalars(select(Aviso).where(Aviso.conversacion_id == conversacion_id)).all()
        for a in avisos:
            a.creado_en = a.actualizado_en = t
            a.enviado_en = t + timedelta(seconds=4)
        s.commit()
        return [(a.id, a.motivo, a.creado_en, a.productos or []) for a in avisos]


def atender_y_clics(
    sesiones,
    negocio_id: int,
    avisos: list,
    mostrados: list[int],
    catalogo_pedido: bool,
    ahora: datetime,
    rnd: random.Random,
) -> int:
    """Simula al dueño (atiende avisos) y al cliente (clics a WhatsApp). Devuelve los clics."""
    clics = 0
    with sesiones() as s:
        for aviso_id, motivo, creado, _productos in avisos:
            a = s.get(Aviso, aviso_id)
            if motivo == "compra" and rnd.random() < 0.7:  # el cliente abre el WhatsApp
                s.add(
                    ClicWhatsapp(
                        negocio_id=negocio_id,
                        origen="aviso",
                        aviso_id=aviso_id,
                        creado_en=creado + timedelta(seconds=rnd.randint(15, 300)),
                    )
                )
                clics += 1
            reciente = ahora - creado < timedelta(hours=10)
            if not reciente and rnd.random() < (0.85 if motivo == "compra" else 0.7):
                minutos = rnd.choice(
                    [rnd.randint(3, 30), rnd.randint(30, 180), rnd.randint(180, 720)]
                )
                a.estado = "atendido"
                a.atendido_en = a.actualizado_en = min(creado + timedelta(minutes=minutos), ahora)
                if motivo == "compra":
                    a.resultado_venta = "vendida" if rnd.random() < 0.6 else "no_vendida"
        base = avisos[0][2] if avisos else None
        if catalogo_pedido or mostrados:
            t = base or (ahora - timedelta(days=rnd.randint(0, 20)))
            if catalogo_pedido and rnd.random() < 0.25:
                s.add(
                    ClicWhatsapp(
                        negocio_id=negocio_id,
                        origen="catalogo",
                        creado_en=t + timedelta(minutes=rnd.randint(2, 20)),
                    )
                )
                clics += 1
            if mostrados and rnd.random() < 0.3:
                s.add(
                    ClicWhatsapp(
                        negocio_id=negocio_id,
                        origen="producto",
                        producto_id=rnd.choice(mostrados),
                        creado_en=t + timedelta(minutes=rnd.randint(1, 15)),
                    )
                )
                clics += 1
        s.commit()
    return clics


def simular(args) -> None:
    config = cargar_configuracion()
    sesiones = crear_fabrica_sesiones(crear_motor())
    with sesiones() as s:
        negocio = s.scalar(select(Negocio).where(Negocio.slug == args.negocio))
        if negocio is None:
            raise SystemExit(f"No existe el negocio {args.negocio}")
        negocio_id = negocio.id
        productos = list(negocio.productos)
        for p in productos:
            _ = [v.talla for v in p.variantes]  # carga las variantes antes de cerrar la sesión
        n0 = len(
            s.scalars(
                select(Conversacion.id).where(Conversacion.ref_externa.like(f"{PREFIJO}%"))
            ).all()
        )
    if not productos:
        raise SystemExit("El negocio no tiene productos")
    motor = construir_motor(config, sesiones, args.falso)
    rnd = random.Random(args.semilla)
    ahora = datetime.now(UTC)
    nombres, pesos = list(ESCENARIOS), list(ESCENARIOS.values())
    respuestas = costo = clics = avisos_total = 0
    for i in range(args.conversaciones):
        escenario = rnd.choices(nombres, weights=pesos)[0]
        canal = "telegram" if rnd.random() < 0.35 else "web"
        conv_id, mostrados, catalogo_pedido = None, [], False
        for texto, foto in mensajes(escenario, productos, rnd):
            r = motor.responder(negocio_id, texto, canal, conv_id, imagen=foto)
            conv_id = r.conversacion_id
            respuestas += 1
            costo += r.registro.costo_pen or 0
            mostrados += [p.id for p in r.productos]
            catalogo_pedido |= "/catalogo/" in r.texto
            time.sleep(args.pausa)
        avisos = fechar(sesiones, conv_id, momento(rnd, args.dias, ahora), n0 + i + 1, rnd)
        avisos_total += len(avisos)
        clics += atender_y_clics(
            sesiones, negocio_id, avisos, mostrados, catalogo_pedido, ahora, rnd
        )
        print(f"{i + 1:3}/{args.conversaciones} {escenario:13} {canal:8} avisos={len(avisos)}")
    print(
        f"\n{args.conversaciones} conversaciones, {respuestas} respuestas, {avisos_total} avisos, "
        f"{clics} clics; costo de modelos S/ {costo:.4f}"
    )


def borrar(args) -> None:
    sesiones = crear_fabrica_sesiones(crear_motor())
    with sesiones() as s:
        negocio = s.scalar(select(Negocio).where(Negocio.slug == args.negocio))
        if negocio is None:
            raise SystemExit(f"No existe el negocio {args.negocio}")
        convs = s.scalars(
            select(Conversacion.id).where(
                Conversacion.negocio_id == negocio.id,
                Conversacion.ref_externa.like(f"{PREFIJO}%"),
            )
        ).all()
        avisos = s.scalars(select(Aviso.id).where(Aviso.conversacion_id.in_(convs))).all()
        # Clics simulados: los de esos avisos y los del catálogo con fecha simulada (0 µs).
        sueltos = [
            c.id
            for c in s.scalars(
                select(ClicWhatsapp).where(
                    ClicWhatsapp.negocio_id == negocio.id, ClicWhatsapp.aviso_id.is_(None)
                )
            )
            if c.creado_en.microsecond == 0
        ]
        s.execute(
            delete(ClicWhatsapp).where(
                ClicWhatsapp.aviso_id.in_(avisos) | ClicWhatsapp.id.in_(sueltos)
            )
        )
        s.execute(delete(Aviso).where(Aviso.id.in_(avisos)))
        s.execute(delete(RegistroRespuesta).where(RegistroRespuesta.conversacion_id.in_(convs)))
        s.execute(delete(Mensaje).where(Mensaje.conversacion_id.in_(convs)))
        s.execute(delete(Conversacion).where(Conversacion.id.in_(convs)))
        s.commit()
    print(
        f"Borradas {len(convs)} conversaciones simuladas, {len(avisos)} avisos "
        f"y {len(sueltos)} clics del catálogo"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--negocio", default="moda-demo")
    parser.add_argument("--conversaciones", type=int, default=50)
    parser.add_argument("--dias", type=int, default=28, help="días hacia atrás que se cubren")
    parser.add_argument("--semilla", type=int, default=7)
    parser.add_argument("--pausa", type=float, default=0.3, help="segundos entre llamadas")
    parser.add_argument("--falso", action="store_true", help="modelo falso (sin red ni costo)")
    parser.add_argument("--borrar", action="store_true", help="borra la actividad simulada")
    args = parser.parse_args()
    borrar(args) if args.borrar else simular(args)


if __name__ == "__main__":
    main()
