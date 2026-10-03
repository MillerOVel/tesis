"""Adaptador para la API de Gemini (REST `generateContent`)."""

import httpx

from app.motor.proveedor import ErrorProveedor, RespuestaLLM, Turno

URL_BASE = "https://generativelanguage.googleapis.com/v1beta"
ROLES = {"cliente": "user", "agente": "model"}


class ProveedorGemini:
    nombre = "gemini"

    def __init__(
        self, clave_api: str, cliente: httpx.Client | None = None, tiempo_espera_s: float = 30
    ) -> None:
        if not clave_api:
            raise ErrorProveedor("Falta GEMINI_API_KEY")
        self._clave = clave_api
        self._cliente = cliente or httpx.Client(timeout=tiempo_espera_s)

    def generar(
        self,
        sistema: str,
        turnos: list[Turno],
        *,
        modelo: str,
        temperatura: float,
        max_tokens_salida: int,
    ) -> RespuestaLLM:
        cuerpo = {
            "systemInstruction": {"parts": [{"text": sistema}]},
            "contents": [{"role": ROLES[t.rol], "parts": [{"text": t.texto}]} for t in turnos],
            "generationConfig": {
                "temperature": temperatura,
                "maxOutputTokens": max_tokens_salida,
            },
        }
        try:
            r = self._cliente.post(
                f"{URL_BASE}/models/{modelo}:generateContent",
                headers={"x-goog-api-key": self._clave},
                json=cuerpo,
            )
        except httpx.HTTPError as exc:
            raise ErrorProveedor(f"Error de red con Gemini: {exc}") from exc
        if r.status_code != 200:
            raise ErrorProveedor(f"Gemini respondió {r.status_code}: {r.text[:300]}")
        return _interpretar(r.json())


def _interpretar(datos: dict) -> RespuestaLLM:
    candidatos = datos.get("candidates") or []
    partes = (candidatos[0].get("content") or {}).get("parts", []) if candidatos else []
    # Las partes marcadas como "thought" son razonamiento interno, no van al cliente.
    texto = "".join(p.get("text", "") for p in partes if not p.get("thought")).strip()
    if not texto:
        motivo = candidatos[0].get("finishReason") if candidatos else datos.get("promptFeedback")
        raise ErrorProveedor(f"Gemini no devolvió texto (motivo: {motivo})")
    uso = datos.get("usageMetadata", {})
    razonamiento = uso.get("thoughtsTokenCount", 0)
    return RespuestaLLM(
        texto=texto,
        tokens_entrada=uso.get("promptTokenCount", 0),
        tokens_salida=uso.get("candidatesTokenCount", 0) + razonamiento,
        tokens_razonamiento=razonamiento,
        version_reportada=datos.get("modelVersion"),
    )
