"""Análisis de imágenes con el modelo multimodal configurado (respuesta JSON validada)."""

import json

from app.config import Configuracion
from app.motor.proveedor import ErrorProveedor, ProveedorLLM, RespuestaLLM
from app.vision.base import DescripcionImagen, PropuestaProducto, UsoModelo

_TEXTO = {"type": "string"}
_LISTA_TEXTO = {"type": "array", "items": _TEXTO}
# Lista de pares en lugar de un objeto libre: los esquemas de respuesta estructurada
# exigen propiedades conocidas.
_ATRIBUTOS = {
    "type": "array",
    "items": {
        "type": "object",
        "properties": {"nombre": _TEXTO, "valor": _TEXTO},
        "required": ["nombre", "valor"],
    },
}

ESQUEMA_DESCRIPCION = {
    "type": "object",
    "properties": {
        "categoria": _TEXTO,
        "colores": _LISTA_TEXTO,
        "descripcion": _TEXTO,
        "es_moda": {"type": "boolean"},
        "atributos": _ATRIBUTOS,
    },
    "required": ["categoria", "colores", "descripcion", "es_moda", "atributos"],
}

ESQUEMA_PRODUCTO = {
    "type": "object",
    "properties": {
        "nombre": _TEXTO,
        "categoria": _TEXTO,
        "descripcion": _TEXTO,
        "colores": _LISTA_TEXTO,
        "talla": {"type": ["string", "null"]},
        "atributos": _ATRIBUTOS,
    },
    "required": ["nombre", "categoria", "descripcion", "colores", "talla", "atributos"],
}


def _uso(r: RespuestaLLM) -> UsoModelo:
    return UsoModelo(r.tokens_entrada, r.tokens_salida, r.tokens_razonamiento)


def _atributos(lista) -> dict[str, str]:
    return {
        str(a["nombre"]).strip(): str(a["valor"]).strip()
        for a in lista or []
        if isinstance(a, dict) and a.get("nombre") and a.get("valor")
    }


def _textos(lista) -> list[str]:
    return [str(x).strip() for x in lista or [] if str(x).strip()]


class AnalizadorLLM:
    """Usa el mismo modelo multimodal de la generación (config/modelos.yaml)."""

    def __init__(self, config: Configuracion, proveedor: ProveedorLLM) -> None:
        self.config = config
        self.proveedor = proveedor

    def _llamar(self, instrucciones: str, imagen: bytes, tipo_mime: str, esquema: dict):
        g = self.config.generacion
        respuesta = self.proveedor.generar_json_con_imagen(
            instrucciones,
            imagen,
            tipo_mime,
            esquema,
            modelo=g.modelo,
            temperatura=g.temperatura,
            max_tokens_salida=g.max_tokens_salida,
            resolucion=self.config.vision.resolucion_imagen,
        )
        try:
            datos = json.loads(respuesta.texto)
        except json.JSONDecodeError as exc:
            raise ErrorProveedor(f"El análisis de la imagen no devolvió JSON: {exc}") from exc
        if not isinstance(datos, dict):
            raise ErrorProveedor("El análisis de la imagen no devolvió un objeto JSON")
        return datos, _uso(respuesta)

    def describir(self, imagen: bytes, tipo_mime: str) -> DescripcionImagen:
        datos, uso = self._llamar(
            self.config.prompt_vision_descripcion, imagen, tipo_mime, ESQUEMA_DESCRIPCION
        )
        return DescripcionImagen(
            categoria=str(datos.get("categoria", "")).strip(),
            colores=_textos(datos.get("colores")),
            descripcion=str(datos.get("descripcion", "")).strip(),
            es_moda=bool(datos.get("es_moda", True)),
            atributos=_atributos(datos.get("atributos")),
            uso=uso,
        )

    def proponer_producto(self, imagen: bytes, tipo_mime: str) -> PropuestaProducto:
        datos, uso = self._llamar(
            self.config.prompt_vision_producto, imagen, tipo_mime, ESQUEMA_PRODUCTO
        )
        talla = datos.get("talla")
        return PropuestaProducto(
            nombre=str(datos.get("nombre", "")).strip(),
            categoria=str(datos.get("categoria", "")).strip(),
            descripcion=str(datos.get("descripcion", "")).strip(),
            colores=_textos(datos.get("colores")),
            talla=str(talla).strip() if talla else None,
            atributos=_atributos(datos.get("atributos")),
            uso=uso,
        )
