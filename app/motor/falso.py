"""Proveedor determinista para pruebas automatizadas (no llama a ninguna API)."""

import json

from app.motor.proveedor import RespuestaLLM, Turno


class ProveedorFalso:
    nombre = "falso"

    def __init__(
        self, texto: str = "¡Hola! ¿En qué te puedo ayudar?", json_imagen: dict | None = None
    ) -> None:
        self.texto = texto
        # Respuesta del análisis de imágenes; por defecto, un polo negro.
        self.json_imagen = json_imagen or {
            "categoria": "polos",
            "colores": ["negro"],
            "descripcion": "Polo negro de manga corta y cuello redondo",
            "es_moda": True,
            "nombre": "Polo negro básico",
            "talla": None,
            "atributos": [{"nombre": "manga", "valor": "corta"}],
        }
        self.llamadas: list[dict] = []
        self.llamadas_imagen: list[dict] = []

    def generar(
        self,
        sistema: str,
        turnos: list[Turno],
        *,
        modelo: str,
        temperatura: float,
        max_tokens_salida: int,
    ) -> RespuestaLLM:
        self.llamadas.append({"sistema": sistema, "turnos": turnos, "modelo": modelo})
        tokens_entrada = len(sistema.split()) + sum(len(t.texto.split()) for t in turnos)
        return RespuestaLLM(
            texto=self.texto,
            tokens_entrada=tokens_entrada,
            tokens_salida=len(self.texto.split()),
            tokens_razonamiento=0,
            version_reportada=f"{modelo}-falso",
        )

    def generar_json_con_imagen(
        self, instrucciones, imagen, tipo_mime, esquema, *, modelo, temperatura,
        max_tokens_salida, resolucion,
    ) -> RespuestaLLM:  # fmt: skip
        self.llamadas_imagen.append(
            {"instrucciones": instrucciones, "tipo_mime": tipo_mime, "resolucion": resolucion}
        )
        return RespuestaLLM(
            texto=json.dumps(self.json_imagen, ensure_ascii=False),
            tokens_entrada=529,
            tokens_salida=40,
            tokens_razonamiento=0,
            version_reportada=f"{modelo}-falso",
        )
