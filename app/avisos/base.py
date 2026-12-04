"""Interfaz del canal por el que el dueño recibe los avisos (intercambiable de proveedor)."""

from typing import Protocol


class ErrorNotificacion(Exception):
    pass


class Notificador(Protocol):
    """Envía un aviso de texto al dueño. `destino` es el identificador del dueño en el canal
    (p. ej., el chat de Telegram que el dueño vinculó desde el panel)."""

    nombre: str

    def enviar(self, destino: str, texto: str) -> None: ...

    def enlace_vinculo(self, codigo: str) -> str | None:
        """Enlace que abre el canal y entrega el código de vínculo; None si no hay canal."""
        ...


class NotificadorNulo:
    """Sin canal configurado: los avisos quedan solo en el panel."""

    nombre = "ninguno"

    def enviar(self, destino: str, texto: str) -> None:
        raise ErrorNotificacion("No hay un canal de avisos configurado")

    def enlace_vinculo(self, codigo: str) -> str | None:
        return None
