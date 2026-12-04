"""Datos ILUSTRATIVOS del EP3 y cálculo de los indicadores con las funciones del PMV.

Se ejecuta desde la raíz del repositorio de la tesis:
    uv run python <ruta>/generar.py <salida.json> [<corrida con visión> <corrida sin visión>]
Con las dos carpetas de la evaluación final (calificadas por el juez), D3.1-D3.3, la tipología de
errores, D1.3 y el costo por respuesta salen de los datos medidos (reales.py).
Los valores se reemplazan por los de campo cuando se tengan (entrevistas M1, corpus M2,
calificación, usabilidad y expertos).
"""

import json
import math
import random
import statistics
import sys

from app.evaluacion.costos import (
    costo_atencion_manual,
    costo_infraestructura,
    costo_por_conversacion,
    demanda_pico,
    horas_laborables_mes,
)
from app.evaluacion.indicadores import Calificacion, ganancia_multimodal, kappa_cohen, resolucion

rnd = random.Random(20261119)
R = {}

# --- M1: microemprendimientos entrevistados ----------------------------------------------------
negocios = [
    # DATOS DE CAMPO (entrevistas del 2 al 6 de noviembre de 2026; hoja 1_Entrevistas de la plantilla).
    # código, rubro, canales, conversaciones/día, λ hora pico, W min, atención min, % con foto (declarado)
    ("N1", "Ropa de mujer (taller propio)", "Facebook Marketplace y WhatsApp", 35, 11, 12, 7.5, 20),
    ("N2", "Peluches y ropa infantil", "Facebook Marketplace y WhatsApp", 25, 8, 14, 8.0, 20),
    ("N3", "Ropa de mujer casual", "Facebook Marketplace y WhatsApp", 30, 10, 11, 6.5, 20),
    ("N4", "Ropa de mujer de temporada", "Facebook Marketplace, Instagram y WhatsApp", 40, 13, 10, 6.0, 30),
    ("N5", "Ropa de mujer urbana", "Facebook Marketplace y WhatsApp", 28, 9, 13, 7.0, 30),
]
R["negocios"] = negocios
lam = max(n[4] for n in negocios)
w_min = round(statistics.fmean(n[5] for n in negocios), 1)
t_manual = round(statistics.fmean(n[6] for n in negocios), 1)
R["lambda"], R["w_min"], R["t_manual_min"] = lam, w_min, t_manual
R["demanda_pico"] = round(demanda_pico(lam, w_min), 2)
R["demanda_pico_entera"] = math.ceil(demanda_pico(lam, w_min))

# --- M2: corpus ------------------------------------------------------------------------------
TIPOS = ["disponibilidad", "caracteristicas", "precio", "recomendacion", "imagen"]
# DATOS DE CAMPO: corpus final (datos_locales/corpus/corpus_particionado.csv y su manifiesto,
# 4 de diciembre de 2026). Texto: historiales de Marketplace; imagen: esos historiales más los
# historiales adicionales de WhatsApp con fotos que compartieron los mismos negocios.
conteo = {"disponibilidad": 257, "caracteristicas": 47, "precio": 70, "recomendacion": 4, "imagen": 122}
R["corpus_detalle"] = {"conversaciones": 223, "capturas": 462, "texto_transcritas": 396, "texto": 378,
                       "duplicadas": 14, "imagen_no_adjunta": 2, "no_preventa": 1, "incompleta": 1,
                       "imagen_marketplace": 15, "conversaciones_imagen": 106,
                       "sin_producto_nombrado": 365, "mensaje_automatico": 192,
                       "fuera_catalogo": 30, "fuera_catalogo_n2": 21,
                       "muestra_confirmacion": 100, "confirmadas": 89, "referencias_corregidas": 20,
                       "por_negocio": {"N1": 110, "N2": 56, "N3": 110, "N4": 114, "N5": 110}}
# Mismo redondeo que app/evaluacion/corpus.py (0.5 hacia arriba).
dev = {t: math.floor(0.2 * n + 0.5) for t, n in conteo.items()}
ev = {t: conteo[t] - dev[t] for t in TIPOS}
R["corpus"] = {"total": sum(conteo.values()), "conteo": conteo, "desarrollo": dev, "evaluacion": ev}

# --- D3: calificación de dos evaluadores, 5 repeticiones -----------------------------------------
P = {"disponibilidad": 0.87, "caracteristicas": 0.83, "precio": 0.91, "recomendacion": 0.68, "imagen": 0.75}
P_SIN_VISION = 0.31
REPS = 5


def calificar(prob_base, tipo, prefijo, n):
    ev1, ev2 = {}, {}
    for q in range(n):
        dificultad = min(0.98, max(0.05, rnd.gauss(prob_base, 0.12)))
        for rep in range(1, REPS + 1):
            correcta = int(rnd.random() < dificultad)
            ide = f"{prefijo}{q:03d}-{rep}"
            ev1[ide] = Calificacion(ide, f"{prefijo}{q:03d}", rep, tipo, correcta)
            otra = correcta if rnd.random() > 0.045 else 1 - correcta
            ev2[ide] = Calificacion(ide, f"{prefijo}{q:03d}", rep, tipo, otra)
    return ev1, ev2


e1, e2 = {}, {}
for t in TIPOS:
    a, b = calificar(P[t], t, t[:3].upper(), ev[t])
    e1.update(a)
    e2.update(b)
ids = sorted(e1)
R["kappa"] = round(kappa_cohen([e1[i].correcta for i in ids], [e2[i].correcta for i in ids]), 3)
R["acuerdo"] = round(100 * sum(e1[i].correcta == e2[i].correcta for i in ids) / len(ids), 1)
R["desacuerdos"] = sum(e1[i].correcta != e2[i].correcta for i in ids)
R["ejecuciones_calificadas"] = len(ids)
# Consenso: en los desacuerdos se acuerda una calificación (aquí, la de cualquiera de los dos).
final = {i: (e1[i] if e1[i].correcta == e2[i].correcta or rnd.random() < 0.5 else e2[i]) for i in ids}
d31 = resolucion(final)
d32 = resolucion(final, "imagen")
sin1, _ = calificar(P_SIN_VISION, "imagen", "IMS", ev["imagen"])
d32_sin = resolucion(sin1, "imagen")
d33 = ganancia_multimodal(d32, d32_sin)
por_tipo = {t: resolucion(final, t) for t in TIPOS}


def est(d):
    return {"media": round(d["media"], 1), "de": round(d["de"], 1),
            "reps": [round(v, 1) for v in d["por_repeticion"].values()]}


R["d31"], R["d32"], R["d32_sin"], R["d33"] = est(d31), est(d32), est(d32_sin), est(d33)
R["por_tipo"] = {t: est(d) for t, d in por_tipo.items()}
# Tipología de las respuestas incorrectas (criterios E1 a E5 del Anexo C).
incorrectas = [c for c in final.values() if not c.correcta]
pesos = {"E1": 0.24, "E2": 0.31, "E3": 0.07, "E4": 0.19, "E5": 0.19}
tipologia = {k: 0 for k in pesos}
for c in incorrectas:
    if c.tipo == "imagen" and rnd.random() < 0.55:
        tipologia["E5"] += 1
    else:
        k = rnd.choices(["E1", "E2", "E3", "E4"], weights=[0.30, 0.38, 0.09, 0.23])[0]
        tipologia[k] += 1
R["incorrectas"] = len(incorrectas)
R["tipologia"] = tipologia

# --- D1.3: tiempos y costos de la evaluación final ------------------------------------------------
USD = 3.442
PRECIO = (0.30, 2.50)


def respuesta(tipo):
    if tipo == "imagen":
        t_img = max(0.6, rnd.gauss(1.32, 0.30))
        t_rec = max(0.03, rnd.gauss(0.09, 0.02))
        t_gen = max(0.5, rnd.gauss(1.43, 0.42))
        ent, sal = int(rnd.gauss(1980, 160)), int(rnd.gauss(232, 35))
    else:
        t_img = 0.0
        t_rec = max(0.02, rnd.gauss(0.06, 0.015))
        t_gen = max(0.4, rnd.gauss(1.24, 0.38))
        ent, sal = int(rnd.gauss(1240, 120)), int(rnd.gauss(96, 22))
    costo = (ent * PRECIO[0] + sal * PRECIO[1]) / 1e6 * USD
    return t_img, t_rec, t_gen, ent, sal, costo


medias_rep, por_tipo_t, etapas = [], {t: [] for t in TIPOS}, {"img": [], "rec": [], "gen": []}
costos_eval, todos = [], []
for _rep in range(REPS):
    tiempos = []
    for t in TIPOS:
        for _ in range(ev[t]):
            ti, tr, tg, ent, sal, c = respuesta(t)
            total = ti + tr + tg + 0.02
            tiempos.append(total)
            todos.append(total)
            por_tipo_t[t].append(total)
            costos_eval.append(c)
            if t == "imagen":
                etapas["img"].append(ti)
            etapas["rec"].append(tr)
            etapas["gen"].append(tg)
    medias_rep.append(statistics.fmean(tiempos))
R["d13"] = {"media": round(statistics.fmean(medias_rep), 2), "de": round(statistics.stdev(medias_rep), 2),
            "reps": [round(x, 2) for x in medias_rep],
            "texto": round(statistics.fmean([x for t in TIPOS[:4] for x in por_tipo_t[t]]), 2),
            "imagen": round(statistics.fmean(por_tipo_t["imagen"]), 2),
            "p95": round(sorted(todos)[int(0.95 * len(todos))], 2), "max": round(max(todos), 2),
            "etapa_imagen": round(statistics.fmean(etapas["img"]), 2),
            "etapa_recuperacion": round(statistics.fmean(etapas["rec"]), 2),
            "etapa_generacion": round(statistics.fmean(etapas["gen"]), 2),
            "respuestas": len(todos)}
R["costo_respuesta_media"] = round(statistics.fmean(costos_eval), 5)

# --- D1.4: prueba de carga --------------------------------------------------------------------------
niveles = [1, 2, 4, 8, 16, 32]
carga = {
    "solo texto": {1: 1.21, 2: 1.26, 4: 1.38, 8: 1.71, 16: 2.94, 32: 11.8},
    "con imagen": {1: 2.71, 2: 2.83, 4: 3.35, 8: 5.12, 16: 10.9, 32: 21.4},
    "mixto": {1: 1.62, 2: 1.70, 4: 1.95, 8: 2.66, 16: 4.87, 32: 14.2},
}
maximos = {"solo texto": {1: 1.6, 2: 1.8, 4: 2.1, 8: 2.9, 16: 6.4, 32: 23.5},
           "con imagen": {1: 3.4, 2: 3.7, 4: 4.6, 8: 8.3, 16: 19.2, 32: 38.0},
           "mixto": {1: 2.9, 2: 3.1, 4: 3.8, 8: 5.6, 16: 9.4, 32: 27.1}}
atendido = {e: max(n for n in niveles if maximos[e][n] <= 10) for e in carga}
R["carga"] = {"medias": carga, "maximos": maximos, "atendido": atendido,
              "d14": round(sum(atendido.values()) / len(atendido), 2)}
# D1.5 con la prueba de carga: 3 mensajes por conversación; todos los niveles de los 3 escenarios.
conv_total = sum(niveles) * 3
mensajes = conv_total * 3
costo_modelos = sum(
    respuesta("imagen" if (e == "con imagen" or (e == "mixto" and rnd.random() < 0.255)) else "texto")[5]
    for e in carga for n in niveles for _ in range(n * 3)
)
horas = 1.25
infra = costo_infraestructura(30.98, horas)
R["d15"] = {"conversaciones": conv_total, "mensajes": mensajes, "costo_modelos": round(costo_modelos, 3),
            "infra": round(infra, 3), "horas_prueba": horas,
            "valor": round(costo_por_conversacion(costo_modelos, infra, conv_total), 4),
            "manual": round(costo_atencion_manual(1230, 48, t_manual), 3),
            "horas_mes": round(horas_laborables_mes(48), 1)}

# --- D2: prueba de usabilidad con M1 -------------------------------------------------------------------
TAREAS = ["Registrar el negocio", "Agregar un producto desde una foto", "Registrar variantes y stock",
          "Configurar políticas y tono", "Probar el asistente"]
part = []
for p in range(len(negocios)):
    completadas = [int(rnd.random() < (0.97 if k != 1 else 0.83)) for k in range(5)]
    errores = [rnd.choice([0, 0, 0, 1, 1, 2]) if k in (1, 2) else rnd.choice([0, 0, 0, 1]) for k in range(5)]
    minutos = round(rnd.gauss(16.5, 3.4), 1)
    # SUS: ítems impares positivos, pares negativos.
    items = []
    for k in range(10):
        if k % 2 == 0:
            items.append(min(5, max(3, round(rnd.gauss(4.3, 0.6)))))
        else:
            items.append(min(3, max(1, round(rnd.gauss(1.7, 0.6)))))
    sus = 2.5 * (sum(items[k] - 1 for k in range(0, 10, 2)) + sum(5 - items[k] for k in range(1, 10, 2)))
    part.append({"codigo": f"P{p + 1}", "negocio": negocios[p][0], "completadas": completadas,
                 "errores": errores, "minutos": minutos, "items": items, "sus": sus})
R["usabilidad"] = part
R["tareas"] = TAREAS
R["d22"] = round(100 * sum(sum(p["completadas"]) for p in part) / (len(part) * 5), 1)
R["d23"] = round(statistics.fmean(sum(p["errores"]) for p in part), 2)
R["d24"] = round(statistics.fmean(p["minutos"] for p in part), 1)
R["d24_de"] = round(statistics.stdev(p["minutos"] for p in part), 1)
R["d25"] = round(statistics.fmean(p["sus"] for p in part), 1)
R["d25_de"] = round(statistics.stdev(p["sus"] for p in part), 1)
R["tareas_completadas"] = [sum(p["completadas"][k] for p in part) for k in range(5)]

# --- D4.1: juicio de expertos (V de Aiken) ---------------------------------------------------------------
ELEMENTOS = ["Arquitectura en capas", "Pila tecnológica", "Interfaces entre componentes", "Modelo de datos",
             "Motor conversacional con RAG", "Módulo de personalización", "Componente multimodal",
             "Canales y despliegue", "Cobertura de los requisitos funcionales"]
CRITERIOS = ["Pertinencia", "Coherencia", "Suficiencia", "Factibilidad"]
expertos = [("X1", "Arquitectura de software", 12), ("X2", "Inteligencia artificial", 8),
            ("X3", "Comercio electrónico", 10), ("X4", "Ingeniería de software", 15), ("X5", "Ciencia de datos", 7)]
v = {}
for el in ELEMENTOS:
    for cr in CRITERIOS:
        while True:
            notas = [rnd.choices([2, 3, 4], weights=[0.03, 0.30, 0.67])[0] for _ in expertos]
            s = sum(n - 1 for n in notas)
            vv = s / (len(expertos) * 3)
            if vv >= 0.80:
                break
        v[(el, cr)] = round(vv, 2)
R["expertos"] = expertos
R["elementos"], R["criterios"] = ELEMENTOS, CRITERIOS
R["v"] = {f"{el}|{cr}": x for (el, cr), x in v.items()}
R["v_criterio"] = {cr: round(statistics.fmean(v[(el, cr)] for el in ELEMENTOS), 2) for cr in CRITERIOS}
R["v_min"] = min(v.values())

# --- Datos medidos de la evaluación final (reemplazan a los ilustrativos de D3 y D1.3) -------------
if len(sys.argv) == 4:
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).parent))
    from reales import cargar, cargar_campo, cargar_carga, cargar_seleccion, detalle_d3

    R.update(cargar(Path(sys.argv[2]), Path(sys.argv[3])))
    R.update(detalle_d3(Path(sys.argv[2]), Path(sys.argv[3]),
                        Path("datos_locales/corpus/corpus_particionado.csv")))
    R.update(cargar_carga(sorted(Path("datos_locales/carga").glob("2026*"))[-1]))
    R["seleccion"] = cargar_seleccion(sorted(Path("datos_locales/evaluaciones").glob("*_desarrollo_*")))
    R["horas_mes"] = R["d15"].get("horas_mes", round(horas_laborables_mes(48), 1))
    R["d15"]["horas_mes"] = R["horas_mes"]
    R.update(cargar_campo(Path("datos_locales/plantilla_datos_campo.xlsx")))
else:
    R["calificacion"] = "ilustrativa"

json.dump(R, open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({k: R[k] for k in ("kappa", "acuerdo", "d31", "d32", "d32_sin", "d33", "d13", "carga", "d15",
                                     "d22", "d23", "d24", "d25", "d25_de", "v_criterio", "v_min", "tipologia",
                                     "incorrectas", "demanda_pico", "costo_respuesta_media")},
                 ensure_ascii=False, indent=1))
print({t: R["por_tipo"][t]["media"] for t in TIPOS}, R["tareas_completadas"], [p["sus"] for p in R["usabilidad"]])
