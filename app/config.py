"""Carga y validación de la configuración versionada (carpeta `config/`).

Toda la configuración que afecta las respuestas (modelo, temperatura, prompts, recuperación,
visión, precios) vive en archivos. La huella (SHA-256 del contenido) se guarda con cada
respuesta para comprobar que las corridas de evaluación usan la misma configuración.
"""

from __future__ import annotations

import hashlib
import os
from datetime import date
from pathlib import Path
from typing import Literal

import yaml
from pydantic import BaseModel, Field

ARCHIVOS = ("modelos.yaml", "precios.yaml", "recuperacion.yaml", "vision.yaml", "agente.yaml")


class ConfigGeneracion(BaseModel):
    proveedor: str
    modelo: str
    version: str
    temperatura: float = Field(ge=0, le=2)
    max_tokens_salida: int = Field(gt=0)
    tiempo_espera_s: float = Field(default=30, gt=0)
    # Solo modelos de razonamiento de OpenAI (p. ej. gpt-6-luna): "none" desactiva el
    # razonamiento, condición para que la API acepte la temperatura configurada.
    esfuerzo_razonamiento: Literal["none", "low", "medium", "high"] | None = None


class Moneda(BaseModel):
    pen_por_usd: float = Field(gt=0)
    fecha: date
    fuente: str


class PrecioModelo(BaseModel):
    entrada_usd_por_millon: float = Field(ge=0)
    salida_usd_por_millon: float = Field(ge=0)
    fecha: date
    fuente: str
    verificado_oficial: bool = False


class ConfigPrecios(BaseModel):
    moneda: Moneda
    modelos: dict[str, PrecioModelo]

    def de(self, modelo: str) -> PrecioModelo:
        try:
            return self.modelos[modelo]
        except KeyError as exc:
            raise ValueError(f"No hay precio configurado para el modelo '{modelo}'") from exc


class ConfigRecuperacion(BaseModel):
    top_k: int = Field(gt=0)
    umbral_similitud: float = Field(ge=-1, le=1)
    politicas: Literal["siempre", "recuperar"]
    modelo_embeddings_texto: str


class ConfigVision(BaseModel):
    habilitada: bool
    estrategia: Literal["clip", "descripcion", "fusion"]
    rrf_k: int = Field(gt=0)
    candidatos_por_ruta: int = Field(gt=0)
    umbral_clip: float = Field(ge=-1, le=1)
    modelo_embeddings_imagen: str
    resolucion_imagen: Literal["baja", "media", "alta"]
    prompt_descripcion: str
    prompt_producto: str
    guardar_imagenes_clientes: bool


class ConfigDerivacion(BaseModel):
    """Derivación al dueño: plantillas del texto que se agrega a la respuesta del cliente."""

    habilitada: bool = False
    canales_sin_envio: list[str] = Field(default_factory=list)
    mensaje_compra: str = ""
    mensaje_consulta: str = ""
    mensaje_sin_whatsapp: str = ""
    texto_whatsapp: str = ""


class ConfigCatalogo(BaseModel):
    """Fotos de los productos en las respuestas y enlace al catálogo web del negocio."""

    fotos_habilitadas: bool = False
    # Fotos por respuesta (las de los productos que el agente presenta).
    max_fotos: int = Field(default=3, ge=0, le=10)
    mensaje_catalogo: str = ""


class ConfigAgente(BaseModel):
    prompt_sistema: str
    tono_por_defecto: str
    max_turnos_historial: int = Field(ge=0)
    mensajes_cliente_en_consulta: int = Field(ge=1)
    derivacion: ConfigDerivacion = Field(default_factory=ConfigDerivacion)
    catalogo: ConfigCatalogo = Field(default_factory=ConfigCatalogo)


class Configuracion(BaseModel):
    generacion: ConfigGeneracion
    precios: ConfigPrecios
    recuperacion: ConfigRecuperacion
    vision: ConfigVision
    agente: ConfigAgente
    prompt_sistema: str
    prompt_vision_descripcion: str
    prompt_vision_producto: str
    huella: str


def _leer_yaml(ruta: Path) -> dict:
    with ruta.open(encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def calcular_huella(directorio: Path, rutas_extra: list[Path]) -> str:
    """SHA-256 del contenido de los archivos de configuración y de los prompts. Los fines de
    línea se normalizan a LF para que la huella coincida en Windows (CRLF) y en Linux."""
    h = hashlib.sha256()
    for ruta in [directorio / nombre for nombre in ARCHIVOS] + rutas_extra:
        h.update(ruta.relative_to(directorio).as_posix().encode())
        h.update(b"\0")
        h.update(ruta.read_bytes().replace(b"\r\n", b"\n"))
        h.update(b"\0")
    return h.hexdigest()


def cargar_configuracion(directorio: str | Path | None = None) -> Configuracion:
    directorio = Path(directorio or os.environ.get("VENDE_CONFIG_DIR", "config")).resolve()
    modelos = _leer_yaml(directorio / "modelos.yaml")
    agente = ConfigAgente(**_leer_yaml(directorio / "agente.yaml"))
    vision = ConfigVision(**_leer_yaml(directorio / "vision.yaml"))
    prompts = [
        directorio / ruta
        for ruta in (agente.prompt_sistema, vision.prompt_descripcion, vision.prompt_producto)
    ]
    leer = [ruta.read_text(encoding="utf-8").strip() for ruta in prompts]
    config = Configuracion(
        generacion=ConfigGeneracion(**modelos["generacion"]),
        precios=ConfigPrecios(**_leer_yaml(directorio / "precios.yaml")),
        recuperacion=ConfigRecuperacion(**_leer_yaml(directorio / "recuperacion.yaml")),
        vision=vision,
        agente=agente,
        prompt_sistema=leer[0],
        prompt_vision_descripcion=leer[1],
        prompt_vision_producto=leer[2],
        huella=calcular_huella(directorio, prompts),
    )
    # Falla al arrancar si el modelo configurado no tiene precio (D1.5 no puede quedar vacío).
    config.precios.de(config.generacion.modelo)
    return config
