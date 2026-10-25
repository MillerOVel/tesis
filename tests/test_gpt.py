import json

import httpx
import pytest

from app.config import ConfigGeneracion
from app.motor.fabrica import crear_proveedor
from app.motor.gpt import ProveedorOpenAI, esquema_estricto
from app.motor.proveedor import ErrorProveedor, Turno
from app.vision.analizador import ESQUEMA_DESCRIPCION, ESQUEMA_PRODUCTO

RESPUESTA = {
    "model": "gpt-6-luna",
    "choices": [
        {"message": {"role": "assistant", "content": " ¡Hola! ¿En qué te ayudo? "},
         "finish_reason": "stop"}
    ],
    "usage": {"prompt_tokens": 40, "completion_tokens": 12,
              "completion_tokens_details": {"reasoning_tokens": 0}},
}  # fmt: skip


def proveedor(manejador, peticiones=None):
    def registrar(req):
        if peticiones is not None:
            peticiones.append(req)
        return manejador(req)

    return ProveedorOpenAI("clave", cliente=httpx.Client(transport=httpx.MockTransport(registrar)))


def test_genera_texto_con_tokens_y_version():
    peticiones = []
    r = proveedor(lambda req: httpx.Response(200, json=RESPUESTA), peticiones).generar(
        "sistema",
        [Turno("cliente", "hola"), Turno("agente", "¡Hola!"), Turno("cliente", "¿precio?")],
        modelo="gpt-6-luna",
        temperatura=0,
        max_tokens_salida=50,
    )
    assert r.texto == "¡Hola! ¿En qué te ayudo?"
    assert (r.tokens_entrada, r.tokens_salida, r.tokens_razonamiento) == (40, 12, 0)
    assert r.version_reportada == "gpt-6-luna"
    req = peticiones[0]
    assert req.url.path == "/v1/chat/completions"
    assert req.headers["authorization"] == "Bearer clave"
    cuerpo = json.loads(req.content)
    assert [m["role"] for m in cuerpo["messages"]] == ["system", "user", "assistant", "user"]
    assert cuerpo["temperature"] == 0 and cuerpo["max_completion_tokens"] == 50


@pytest.mark.parametrize(("resolucion", "detalle"), [("baja", "low"), ("media", "auto"),
                                                     ("alta", "high")])  # fmt: skip
def test_imagen_con_json_estricto(resolucion, detalle):
    peticiones = []
    respuesta = {**RESPUESTA, "choices": [{"message": {"content": '{"es_moda": true}'}}]}
    r = proveedor(lambda req: httpx.Response(200, json=respuesta), peticiones)
    r = r.generar_json_con_imagen(
        "describe", b"\x89PNG", "image/png", ESQUEMA_DESCRIPCION,
        modelo="gpt-6-luna", temperatura=0, max_tokens_salida=200,
        resolucion=resolucion,
    )  # fmt: skip
    assert json.loads(r.texto) == {"es_moda": True}
    cuerpo = json.loads(peticiones[0].content)
    imagen, texto = cuerpo["messages"][0]["content"]
    assert imagen["image_url"] == {"url": "data:image/png;base64,iVBORw==", "detail": detalle}
    assert texto == {"type": "text", "text": "describe"}
    formato = cuerpo["response_format"]
    assert formato["type"] == "json_schema" and formato["json_schema"]["strict"] is True


def test_esquema_estricto():
    for esquema in (ESQUEMA_DESCRIPCION, ESQUEMA_PRODUCTO):
        estricto = esquema_estricto(esquema)
        assert estricto["additionalProperties"] is False
        assert set(estricto["required"]) == set(estricto["properties"])
        atributos = estricto["properties"]["atributos"]["items"]
        assert atributos["additionalProperties"] is False
    # Una propiedad opcional pasa a admitir null; el original no cambia.
    original = {"type": "object", "properties": {"a": {"type": "string"},
                "b": {"type": "string"}}, "required": ["a"]}  # fmt: skip
    estricto = esquema_estricto(original)
    assert estricto["properties"]["b"]["type"] == ["string", "null"]
    assert estricto["properties"]["a"]["type"] == "string"
    assert original["required"] == ["a"] and "additionalProperties" not in original


def test_errores():
    with pytest.raises(ErrorProveedor, match="429"):
        proveedor(lambda req: httpx.Response(429, json={"error": "cuota"})).generar(
            "s", [], modelo="m", temperatura=0, max_tokens_salida=5
        )
    rechazo = {"choices": [{"message": {"content": None, "refusal": "No puedo"}}]}
    with pytest.raises(ErrorProveedor, match="No puedo"):
        proveedor(lambda req: httpx.Response(200, json=rechazo)).generar(
            "s", [], modelo="m", temperatura=0, max_tokens_salida=5
        )

    def caida(req):
        raise httpx.ConnectError("sin red")

    with pytest.raises(ErrorProveedor, match="ConnectError"):
        proveedor(caida).generar("s", [], modelo="m", temperatura=0, max_tokens_salida=5)
    with pytest.raises(ErrorProveedor, match="OPENAI_API_KEY"):
        ProveedorOpenAI("")


def test_fabrica_crea_openai(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "clave")
    config = ConfigGeneracion(
        proveedor="openai", modelo="gpt-6-luna", version="gpt-6-luna",
        temperatura=0, max_tokens_salida=100, esfuerzo_razonamiento="none",
    )  # fmt: skip
    creado = crear_proveedor(config)
    assert creado.nombre == "openai" and creado._esfuerzo == "none"


@pytest.mark.parametrize(
    ("esfuerzo", "esperado"),
    [
        (None, {"temperature": 0}),
        ("none", {"reasoning_effort": "none", "temperature": 0}),
        # Con razonamiento activo la API rechaza la temperatura: no se envía.
        ("low", {"reasoning_effort": "low"}),
    ],
)
def test_razonamiento_y_temperatura(esfuerzo, esperado):
    peticiones = []
    p = ProveedorOpenAI(
        "clave",
        cliente=httpx.Client(
            transport=httpx.MockTransport(
                lambda req: peticiones.append(req) or httpx.Response(200, json=RESPUESTA)
            )
        ),
        esfuerzo_razonamiento=esfuerzo,
    )
    p.generar("s", [Turno("cliente", "hola")], modelo="gpt-6-luna", temperatura=0,
              max_tokens_salida=5)  # fmt: skip
    p.generar_json_con_imagen(
        "describe", b"PNG", "image/png", ESQUEMA_DESCRIPCION,
        modelo="gpt-6-luna", temperatura=0, max_tokens_salida=5, resolucion="media",
    )  # fmt: skip
    for req in peticiones:
        cuerpo = json.loads(req.content)
        claves = {k: cuerpo[k] for k in ("temperature", "reasoning_effort") if k in cuerpo}
        assert claves == esperado
