import os

from app.config import ConfigGeneracion
from app.motor.falso import ProveedorFalso
from app.motor.gemini import ProveedorGemini
from app.motor.gpt import ProveedorOpenAI
from app.motor.proveedor import ProveedorLLM


def crear_proveedor(config: ConfigGeneracion) -> ProveedorLLM:
    if config.proveedor == "gemini":
        return ProveedorGemini(
            os.environ.get("GEMINI_API_KEY", ""), tiempo_espera_s=config.tiempo_espera_s
        )
    if config.proveedor == "openai":
        return ProveedorOpenAI(
            os.environ.get("OPENAI_API_KEY", ""),
            tiempo_espera_s=config.tiempo_espera_s,
            esfuerzo_razonamiento=config.esfuerzo_razonamiento,
        )
    if config.proveedor == "falso":
        return ProveedorFalso()
    raise ValueError(f"Proveedor no soportado: {config.proveedor}")
