import httpx
import pytest

from app.motor.gemini import ProveedorGemini
from app.motor.proveedor import ErrorProveedor, Turno

RESPUESTA = {
    "candidates": [
        {
            "content": {
                "role": "model",
                "parts": [
                    {"text": "pensando…", "thought": True},
                    {"text": "¡Hola! ¿En qué te ayudo?"},
                ],
            },
            "finishReason": "STOP",
        }
    ],
    "usageMetadata": {"promptTokenCount": 40, "candidatesTokenCount": 10, "thoughtsTokenCount": 25},
    "modelVersion": "gemini-3.5-flash-lite",
}


def proveedor(manejador):
    return ProveedorGemini("clave", cliente=httpx.Client(transport=httpx.MockTransport(manejador)))


def generar(p):
    return p.generar(
        "sistema",
        [Turno("cliente", "hola")],
        modelo="gemini-x",
        temperatura=0,
        max_tokens_salida=50,
    )


def test_interpreta_texto_tokens_y_version():
    peticiones = []

    def manejador(req):
        peticiones.append(req)
        return httpx.Response(200, json=RESPUESTA)

    r = generar(proveedor(manejador))
    assert r.texto == "¡Hola! ¿En qué te ayudo?"
    assert r.tokens_entrada == 40
    assert r.tokens_salida == 35  # salida + razonamiento
    assert r.tokens_razonamiento == 25
    assert r.version_reportada == "gemini-3.5-flash-lite"
    req = peticiones[0]
    assert req.url.path.endswith("/models/gemini-x:generateContent")
    assert req.headers["x-goog-api-key"] == "clave"
    cuerpo = __import__("json").loads(req.content)
    assert cuerpo["generationConfig"]["temperature"] == 0
    assert cuerpo["contents"][0]["role"] == "user"


def test_error_http_se_convierte_en_error_de_proveedor():
    with pytest.raises(ErrorProveedor, match="429"):
        generar(proveedor(lambda req: httpx.Response(429, json={"error": "cuota"})))


def test_respuesta_sin_texto_es_error():
    vacia = {"candidates": [{"finishReason": "SAFETY"}]}
    with pytest.raises(ErrorProveedor, match="SAFETY"):
        generar(proveedor(lambda req: httpx.Response(200, json=vacia)))


def test_exige_clave():
    with pytest.raises(ErrorProveedor):
        ProveedorGemini("")
