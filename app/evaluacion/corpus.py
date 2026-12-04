"""Corpus de consultas de preventa (M2): lectura, validación y partición 20/80.

Formato CSV (UTF-8, una fila por consulta), columnas:

- `id`: único en el corpus.
- `negocio`: slug del negocio en el PMV (su catálogo es el que responde la consulta).
- `tipo_consulta`: disponibilidad, caracteristicas, precio, recomendacion o imagen.
- `texto`: mensaje del cliente, anonimizado (puede quedar vacío si solo envió una foto).
- `ruta_imagen`: relativa a la carpeta del CSV; obligatoria si y solo si el tipo es imagen.
- `respuesta_referencia`: respuesta correcta según el catálogo, confirmada por el dueño (M1).
- `productos_esperados`: nombres de productos del catálogo separados por ";"; vacío si lo
  correcto es responder que no hay un producto así.
- `particion`: desarrollo o evaluacion; vacía antes de particionar.
"""

from __future__ import annotations

import csv
import hashlib
import math
import os
import random
import unicodedata
from dataclasses import dataclass, replace
from pathlib import Path

import yaml
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.datos.modelos import Negocio

TIPOS = ("disponibilidad", "caracteristicas", "precio", "recomendacion", "imagen")
PARTICIONES = ("desarrollo", "evaluacion")
COLUMNAS = (
    "id",
    "negocio",
    "tipo_consulta",
    "texto",
    "ruta_imagen",
    "respuesta_referencia",
    "productos_esperados",
    "particion",
)
SEPARADOR_PRODUCTOS = ";"


class ConfigParticion(BaseModel):
    fraccion_desarrollo: float = Field(gt=0, lt=1)
    semilla: int


class ConfigCostos(BaseModel):
    rmv_pen: float = Field(gt=0)
    horas_semanales: float = Field(gt=0, le=168)
    infraestructura_pen_mes: float | None = Field(default=None, ge=0)


class ConfigEscenarioCarga(BaseModel):
    nombre: str
    tipos: list[str] | None = None


class ConfigCarga(BaseModel):
    umbral_respuesta_s: float = Field(gt=0)
    mensajes_por_conversacion: int = Field(ge=1)
    niveles: list[int] = Field(min_length=1)
    pausa_entre_niveles_s: float = Field(ge=0)
    semilla: int
    escenarios: list[ConfigEscenarioCarga] = Field(min_length=1)


class ConfigJuez(BaseModel):
    modelo: str
    nombre_modelo: str
    criterios: str  # relativo a la carpeta de configuración
    muestra_humana: int = Field(ge=1)
    semilla: int
    kappa_minimo: float = Field(gt=0, le=1)


class ConfigEvaluacion(BaseModel):
    particion: ConfigParticion
    repeticiones: int = Field(ge=1)
    costos: ConfigCostos
    prueba_carga: ConfigCarga
    juez: ConfigJuez | None = None


def cargar_config_evaluacion(directorio: str | Path | None = None) -> ConfigEvaluacion:
    directorio = Path(directorio or os.environ.get("VENDE_CONFIG_DIR", "config"))
    with (directorio / "evaluacion.yaml").open(encoding="utf-8") as f:
        return ConfigEvaluacion(**yaml.safe_load(f))


@dataclass(frozen=True)
class Consulta:
    id: str
    negocio: str
    tipo: str
    texto: str
    ruta_imagen: str
    respuesta_referencia: str
    productos_esperados: tuple[str, ...]
    particion: str | None
    # Ruta absoluta de la foto (ruta_imagen resuelta desde la carpeta del CSV).
    imagen: Path | None = None


class ErrorCorpus(ValueError):
    def __init__(self, errores: list[str]) -> None:
        self.errores = errores
        super().__init__("\n".join(errores))


def normalizar(texto: str) -> str:
    """Minúsculas, sin tildes y con espacios simples (para comparar tipos y nombres)."""
    sin_tildes = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return " ".join(sin_tildes.lower().split())


def leer_corpus(ruta: str | Path) -> list[Consulta]:
    """Lee y valida el corpus. Reúne todos los errores (con su línea) antes de fallar."""
    ruta = Path(ruta)
    base = ruta.parent
    # utf-8-sig: acepta el BOM que agrega Excel al guardar como CSV UTF-8.
    with ruta.open(encoding="utf-8-sig", newline="") as f:
        lector = csv.DictReader(f)
        faltantes = [c for c in COLUMNAS if c not in (lector.fieldnames or [])]
        if faltantes:
            raise ErrorCorpus([f"Faltan columnas: {', '.join(faltantes)}"])
        filas = list(lector)

    consultas, errores, vistos = [], [], set()
    for linea, fila in enumerate(filas, start=2):
        valor = {c: (fila.get(c) or "").strip() for c in COLUMNAS}
        error = _errores_fila(valor, base, vistos)
        errores += [f"Línea {linea} (id {valor['id'] or '—'}): {e}" for e in error]
        vistos.add(valor["id"])
        if error:
            continue
        consultas.append(
            Consulta(
                id=valor["id"],
                negocio=valor["negocio"],
                tipo=normalizar(valor["tipo_consulta"]),
                texto=valor["texto"],
                ruta_imagen=valor["ruta_imagen"],
                respuesta_referencia=valor["respuesta_referencia"],
                productos_esperados=tuple(
                    p.strip()
                    for p in valor["productos_esperados"].split(SEPARADOR_PRODUCTOS)
                    if p.strip()
                ),
                particion=normalizar(valor["particion"]) or None,
                imagen=(base / valor["ruta_imagen"]).resolve() if valor["ruta_imagen"] else None,
            )
        )
    if consultas and len({c.particion is None for c in consultas}) > 1:
        errores.append("Algunas consultas tienen partición y otras no: particiona todo el corpus.")
    if errores:
        raise ErrorCorpus(errores)
    if not consultas:
        raise ErrorCorpus(["El corpus no tiene consultas."])
    return consultas


def _errores_fila(valor: dict[str, str], base: Path, vistos: set[str]) -> list[str]:
    errores = []
    if not valor["id"]:
        errores.append("falta el id")
    elif valor["id"] in vistos:
        errores.append("id repetido")
    if not valor["negocio"]:
        errores.append("falta el negocio")
    tipo = normalizar(valor["tipo_consulta"])
    if tipo not in TIPOS:
        errores.append(f"tipo «{valor['tipo_consulta']}» no válido (usa: {', '.join(TIPOS)})")
    if tipo == "imagen":
        if not valor["ruta_imagen"]:
            errores.append("una consulta de tipo imagen necesita ruta_imagen")
        elif not (base / valor["ruta_imagen"]).is_file():
            errores.append(f"no existe la imagen {valor['ruta_imagen']}")
    else:
        if valor["ruta_imagen"]:
            errores.append("solo las consultas de tipo imagen llevan ruta_imagen")
        if not valor["texto"]:
            errores.append("falta el texto de la consulta")
    if not valor["respuesta_referencia"]:
        errores.append("falta la respuesta de referencia")
    if valor["particion"] and normalizar(valor["particion"]) not in PARTICIONES:
        errores.append(f"partición «{valor['particion']}» no válida (usa: desarrollo, evaluacion)")
    return errores


def escribir_corpus(consultas: list[Consulta], ruta: str | Path) -> None:
    with Path(ruta).open("w", encoding="utf-8", newline="") as f:
        escritor = csv.writer(f, lineterminator="\n")
        escritor.writerow(COLUMNAS)
        for c in consultas:
            escritor.writerow(
                [
                    c.id,
                    c.negocio,
                    c.tipo,
                    c.texto,
                    c.ruta_imagen,
                    c.respuesta_referencia,
                    SEPARADOR_PRODUCTOS.join(c.productos_esperados),
                    c.particion or "",
                ]
            )


def particionar(consultas: list[Consulta], fraccion: float, semilla: int) -> list[Consulta]:
    """Partición estratificada por tipo de consulta (Raschka, 2018).

    En cada tipo se ordenan los ids, se barajan con la semilla y el primer
    round(n × fracción) va a desarrollo. Así se conserva la proporción de cada tipo (incluida
    la de consultas con imagen) en ambos subconjuntos. Conserva el orden de entrada.
    """
    if any(c.particion for c in consultas):
        raise ErrorCorpus(["El corpus ya está particionado; la partición no se rehace."])
    azar = random.Random(semilla)
    desarrollo: set[str] = set()
    for tipo in TIPOS:
        ids = sorted(c.id for c in consultas if c.tipo == tipo)
        azar.shuffle(ids)
        # Redondeo al entero más cercano (0.5 hacia arriba), no el redondeo bancario de round().
        desarrollo.update(ids[: math.floor(len(ids) * fraccion + 0.5)])
    return [
        replace(c, particion="desarrollo" if c.id in desarrollo else "evaluacion")
        for c in consultas
    ]


def resumen(consultas: list[Consulta]) -> dict[str, dict[str, int]]:
    """Consultas por tipo y partición (con totales)."""
    filas = {}
    for tipo in (*TIPOS, "total"):
        del_tipo = [c for c in consultas if tipo in (c.tipo, "total")]
        filas[tipo] = {
            "total": len(del_tipo),
            **{p: sum(c.particion == p for c in del_tipo) for p in PARTICIONES},
        }
    return filas


def huella_archivo(ruta: str | Path) -> str:
    return hashlib.sha256(Path(ruta).read_bytes()).hexdigest()


def validar_contra_catalogo(sesion: Session, consultas: list[Consulta]) -> list[str]:
    """Errores si un negocio no existe en el PMV o un producto esperado no está en su catálogo."""
    errores = []
    catalogos: dict[str, set[str] | None] = {}
    for c in consultas:
        if c.negocio not in catalogos:
            negocio = sesion.scalar(select(Negocio).where(Negocio.slug == c.negocio))
            catalogos[c.negocio] = (
                {normalizar(p.nombre) for p in negocio.productos} if negocio else None
            )
            if negocio is None:
                errores.append(f"El negocio «{c.negocio}» no existe en el PMV.")
        nombres = catalogos[c.negocio]
        if nombres is None:
            continue
        for producto in c.productos_esperados:
            if normalizar(producto) not in nombres:
                errores.append(f"{c.id}: «{producto}» no está en el catálogo de {c.negocio}.")
    return errores
