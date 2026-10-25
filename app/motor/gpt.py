"""Adaptador para la API de OpenAI (REST Chat Completions).

Misma interfaz que el adaptador de Gemini, así el motor y la visión no cambian al cambiar de
proveedor (D1.2). Modelo candidato: gpt-6-luna, que acepta texto e imágenes y es un modelo de
razonamiento: la API acepta `temperature` solo con `reasoning_effort: "none"`. Documentación
verificada el 25 de octubre de 2026:
https://developers.openai.com/api/docs/models/gpt-6-luna
https://developers.openai.com/api/docs/guides/latest-model
"""

import base64
import copy

import httpx

from app.motor.proveedor import ErrorProveedor, Resolucion, RespuestaLLM, Turno

URL_BASE = "https://api.openai.com/v1"
ROLES = {"cliente": "user", "agente": "assistant"}
# OpenAI no tiene resolución media: "auto" deja que la API elija según el tamaño de la foto.
DETALLES = {"baja": "low", "media": "auto", "alta": "high"}


class ProveedorOpenAI:
    nombre = "openai"

    def __init__(
        self,
        clave_api: str,
        cliente: httpx.Client | None = None,
        tiempo_espera_s: float = 30,
        esfuerzo_razonamiento: str | None = None,
    ) -> None:
        if not clave_api:
            raise ErrorProveedor("Falta OPENAI_API_KEY")
        self._clave = clave_api
        self._cliente = cliente or httpx.Client(timeout=tiempo_espera_s)
        self._esfuerzo = esfuerzo_razonamiento

    def _muestreo(self, temperatura: float) -> dict:
        """Parámetros de muestreo y razonamiento. Con razonamiento activo la API rechaza
        `temperature`, así que solo se envía sin razonamiento ("none") o en modelos que no
        razonan (sin esfuerzo configurado)."""
        if self._esfuerzo is None:
            return {"temperature": temperatura}
        if self._esfuerzo == "none":
            return {"reasoning_effort": "none", "temperature": temperatura}
        return {"reasoning_effort": self._esfuerzo}

    def generar(
        self,
        sistema: str,
        turnos: list[Turno],
        *,
        modelo: str,
        temperatura: float,
        max_tokens_salida: int,
    ) -> RespuestaLLM:
        mensajes = [{"role": "system", "content": sistema}] + [
            {"role": ROLES[t.rol], "content": t.texto} for t in turnos
        ]
        return self._llamar(
            {
                "model": modelo,
                "messages": mensajes,
                **self._muestreo(temperatura),
                "max_completion_tokens": max_tokens_salida,
            }
        )

    def generar_json_con_imagen(
        self,
        instrucciones: str,
        imagen: bytes,
        tipo_mime: str,
        esquema: dict,
        *,
        modelo: str,
        temperatura: float,
        max_tokens_salida: int,
        resolucion: Resolucion,
    ) -> RespuestaLLM:
        url = f"data:{tipo_mime};base64,{base64.b64encode(imagen).decode('ascii')}"
        return self._llamar(
            {
                "model": modelo,
                "messages": [
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "image_url",
                                "image_url": {"url": url, "detail": DETALLES[resolucion]},
                            },
                            {"type": "text", "text": instrucciones},
                        ],
                    }
                ],
                **self._muestreo(temperatura),
                "max_completion_tokens": max_tokens_salida,
                "response_format": {
                    "type": "json_schema",
                    "json_schema": {
                        "name": "analisis_imagen",
                        "schema": esquema_estricto(esquema),
                        "strict": True,
                    },
                },
            }
        )

    def _llamar(self, cuerpo: dict) -> RespuestaLLM:
        try:
            r = self._cliente.post(
                f"{URL_BASE}/chat/completions",
                headers={"Authorization": f"Bearer {self._clave}"},
                json=cuerpo,
            )
        except httpx.HTTPError as exc:
            raise ErrorProveedor(f"Error de red con OpenAI: {type(exc).__name__}") from exc
        if r.status_code != 200:
            raise ErrorProveedor(f"OpenAI respondió {r.status_code}: {r.text[:300]}")
        return _interpretar(r.json())


def esquema_estricto(esquema: dict) -> dict:
    """Adapta un JSON Schema al modo estricto de OpenAI: todo objeto lleva
    `additionalProperties: false` y declara todas sus propiedades como requeridas; las que
    eran opcionales pasan a admitir null."""
    esquema = copy.deepcopy(esquema)

    def ajustar(nodo: dict) -> None:
        if nodo.get("type") == "object" and "properties" in nodo:
            requeridas = set(nodo.get("required", []))
            for nombre, propiedad in nodo["properties"].items():
                ajustar(propiedad)
                if nombre not in requeridas:
                    tipo = propiedad.get("type")
                    tipos = tipo if isinstance(tipo, list) else [tipo]
                    if "null" not in tipos:
                        propiedad["type"] = [*tipos, "null"]
            nodo["required"] = list(nodo["properties"])
            nodo["additionalProperties"] = False
        if isinstance(nodo.get("items"), dict):
            ajustar(nodo["items"])

    ajustar(esquema)
    return esquema


def _interpretar(datos: dict) -> RespuestaLLM:
    opciones = datos.get("choices") or []
    mensaje = opciones[0].get("message", {}) if opciones else {}
    texto = (mensaje.get("content") or "").strip()
    if not texto:
        motivo = mensaje.get("refusal") or (opciones[0].get("finish_reason") if opciones else None)
        raise ErrorProveedor(f"OpenAI no devolvió texto (motivo: {motivo})")
    uso = datos.get("usage", {})
    razonamiento = (uso.get("completion_tokens_details") or {}).get("reasoning_tokens", 0)
    return RespuestaLLM(
        texto=texto,
        tokens_entrada=uso.get("prompt_tokens", 0),
        # completion_tokens ya incluye los de razonamiento.
        tokens_salida=uso.get("completion_tokens", 0),
        tokens_razonamiento=razonamiento,
        version_reportada=datos.get("model"),
    )
