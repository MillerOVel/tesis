"""Prueba de carga (D1.4): conversaciones simultáneas contra la API de mensajes del PMV.

D1.4 = ΣAᵢ / n (ISO/IEC 25023, PCa-2-G); Aᵢ = máximo de conversaciones simultáneas atendidas en
el escenario de carga i; n = escenarios.

Definición operativa (registrada en el historial de decisiones): en cada escenario se lanzan
niveles crecientes de conversaciones simultáneas; cada conversación envía sus mensajes en orden,
como un cliente. Un nivel queda *atendido* si todas sus conversaciones reciben todas sus
respuestas sin error y cada una en ≤ `umbral_s` (10 s, el criterio de D1.3; Nielsen, 1993),
medido desde el cliente. Aᵢ es el mayor nivel atendido antes del primero que no lo es.
"""

from __future__ import annotations

import asyncio
import random
import statistics
import time
from dataclasses import dataclass, field

import httpx

from app.evaluacion.corpus import Consulta

CANAL = "carga"


@dataclass(frozen=True)
class Escenario:
    nombre: str
    # Tipos de consulta que usa el escenario; None = todo el corpus (escenario mixto).
    tipos: tuple[str, ...] | None = None


@dataclass
class Respuesta:
    escenario: str
    nivel: int
    conversacion: int
    turno: int
    consulta_id: str
    estado: str  # "ok", "error_modelo", "http_<código>" o "red"
    ms_cliente: float
    t_total_ms: float | None = None
    tokens_entrada: int = 0
    tokens_salida: int = 0
    costo_pen: float = 0.0
    conversacion_id: str | None = None


@dataclass
class ResultadoNivel:
    nivel: int
    conversaciones: list[list[Respuesta]]
    mensajes_por_conversacion: int
    umbral_s: float

    def atendida(self, respuestas: list[Respuesta]) -> bool:
        return len(respuestas) == self.mensajes_por_conversacion and all(
            r.estado == "ok" and r.ms_cliente <= self.umbral_s * 1000 for r in respuestas
        )

    @property
    def atendidas(self) -> int:
        return sum(self.atendida(c) for c in self.conversaciones)

    @property
    def completo(self) -> bool:
        return self.atendidas == self.nivel

    @property
    def respuestas(self) -> list[Respuesta]:
        return [r for c in self.conversaciones for r in c]


@dataclass
class ResultadoEscenario:
    escenario: Escenario
    niveles: list[ResultadoNivel] = field(default_factory=list)

    @property
    def capacidad(self) -> int:
        """Aᵢ: mayor nivel atendido antes del primero que no lo es (0 si falla el primero)."""
        capacidad = 0
        for nivel in self.niveles:
            if not nivel.completo:
                break
            capacidad = nivel.nivel
        return capacidad


def capacidad_d14(resultados: list[ResultadoEscenario]) -> float:
    """D1.4 = ΣAᵢ / n."""
    if not resultados:
        raise ValueError("Sin escenarios de carga.")
    return sum(r.capacidad for r in resultados) / len(resultados)


def guiones(
    consultas: list[Consulta], escenario: Escenario, conversaciones: int, mensajes: int,
    semilla: int,
) -> list[list[Consulta]]:  # fmt: skip
    """Mensajes de cada conversación simulada, elegidos del corpus con una semilla fija."""
    disponibles = sorted(
        (c for c in consultas if escenario.tipos is None or c.tipo in escenario.tipos),
        key=lambda c: c.id,
    )
    if not disponibles:
        raise ValueError(f"El escenario «{escenario.nombre}» no tiene consultas en el corpus.")
    azar = random.Random(f"{semilla}:{escenario.nombre}:{conversaciones}")
    return [[azar.choice(disponibles) for _ in range(mensajes)] for _ in range(conversaciones)]


async def _conversar(
    http: httpx.AsyncClient, slug: str, guion: list[Consulta], escenario: str, nivel: int,
    numero: int, umbral_s: float,
) -> list[Respuesta]:  # fmt: skip
    respuestas, conversacion_id = [], ""
    for turno, consulta in enumerate(guion, start=1):
        archivos = None
        if consulta.imagen:
            archivos = {"imagen": (consulta.imagen.name, consulta.imagen.read_bytes())}
        datos = {"texto": consulta.texto, "canal": CANAL, "conversacion_id": conversacion_id}
        inicio = time.perf_counter()
        try:
            r = await http.post(f"/api/{slug}/mensajes", data=datos, files=archivos)
            ms = (time.perf_counter() - inicio) * 1000
        except httpx.HTTPError:
            ms = (time.perf_counter() - inicio) * 1000
            respuestas.append(Respuesta(escenario, nivel, numero, turno, consulta.id, "red", ms))
            break
        if r.status_code != 200:
            respuestas.append(
                Respuesta(escenario, nivel, numero, turno, consulta.id, f"http_{r.status_code}", ms)
            )
            break
        cuerpo = r.json()
        conversacion_id = cuerpo["conversacion_id"]
        respuestas.append(
            Respuesta(
                escenario,
                nivel,
                numero,
                turno,
                consulta.id,
                "ok" if cuerpo.get("resultado") == "ok" else "error_modelo",
                ms,
                cuerpo.get("t_total_ms"),
                cuerpo.get("tokens_entrada", 0),
                cuerpo.get("tokens_salida", 0),
                cuerpo.get("costo_pen", 0.0),
                conversacion_id,
            )  # fmt: skip
        )
        # Un cliente que no recibe respuesta a tiempo abandona la conversación.
        if respuestas[-1].estado != "ok" or ms > umbral_s * 1000:
            break
    return respuestas


async def ejecutar_nivel(
    http: httpx.AsyncClient, slug: str, escenario: Escenario, guiones_nivel: list[list[Consulta]],
    umbral_s: float,
) -> ResultadoNivel:  # fmt: skip
    nivel = len(guiones_nivel)
    conversaciones = await asyncio.gather(
        *(
            _conversar(http, slug, g, escenario.nombre, nivel, i, umbral_s)
            for i, g in enumerate(guiones_nivel, start=1)
        )
    )
    mensajes = len(guiones_nivel[0]) if guiones_nivel else 0
    return ResultadoNivel(nivel, list(conversaciones), mensajes, umbral_s)


async def ejecutar_escenario(
    http: httpx.AsyncClient, slug: str, consultas: list[Consulta], escenario: Escenario,
    niveles: list[int], mensajes: int, umbral_s: float, semilla: int, pausa_s: float = 0,
    al_terminar_nivel=None,
) -> ResultadoEscenario:  # fmt: skip
    """Sube de nivel hasta el primero que no se atiende por completo."""
    resultado = ResultadoEscenario(escenario)
    for i, nivel in enumerate(sorted(niveles)):
        if i and pausa_s:
            await asyncio.sleep(pausa_s)
        g = guiones(consultas, escenario, nivel, mensajes, semilla)
        resultado_nivel = await ejecutar_nivel(http, slug, escenario, g, umbral_s)
        resultado.niveles.append(resultado_nivel)
        if al_terminar_nivel:
            al_terminar_nivel(resultado_nivel)
        if not resultado_nivel.completo:
            break
    return resultado


def resumen_nivel(nivel: ResultadoNivel) -> dict:
    tiempos = sorted(r.ms_cliente / 1000 for r in nivel.respuestas if r.estado == "ok")
    estados: dict[str, int] = {}
    for r in nivel.respuestas:
        estados[r.estado] = estados.get(r.estado, 0) + 1
    return {
        "nivel": nivel.nivel,
        "atendidas": nivel.atendidas,
        "completo": nivel.completo,
        "respuestas": len(nivel.respuestas),
        "estados": estados,
        "tiempo_medio_s": statistics.fmean(tiempos) if tiempos else None,
        "tiempo_p95_s": tiempos[max(0, round(0.95 * len(tiempos)) - 1)] if tiempos else None,
        "tiempo_max_s": tiempos[-1] if tiempos else None,
        "costo_pen": sum(r.costo_pen for r in nivel.respuestas),
    }


def conversaciones_atendidas(resultados: list[ResultadoEscenario]) -> int:
    return sum(n.atendidas for r in resultados for n in r.niveles)


def costo_modelos(resultados: list[ResultadoEscenario]) -> float:
    """Costo de modelos de todas las respuestas de la prueba (también las fallidas)."""
    return sum(x.costo_pen for r in resultados for n in r.niveles for x in n.respuestas)


def solicitudes_previstas(escenarios: int, niveles: list[int], mensajes: int) -> int:
    """Máximo de mensajes que enviará la prueba si todos los niveles se atienden."""
    return escenarios * sum(niveles) * mensajes
