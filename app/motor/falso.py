"""Proveedor determinista para pruebas automatizadas (no llama a ninguna API)."""

from app.motor.proveedor import RespuestaLLM, Turno


class ProveedorFalso:
    nombre = "falso"

    def __init__(self, texto: str = "¡Hola! ¿En qué te puedo ayudar?") -> None:
        self.texto = texto
        self.llamadas: list[dict] = []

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
