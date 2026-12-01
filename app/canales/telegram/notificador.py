"""Avisos al dueño por Telegram, con el mismo bot que atiende a los clientes.

Solo usa sendMessage y getMe, que no compiten con el sondeo largo (getUpdates) del bot.
"""

import threading

from app.avisos.base import ErrorNotificacion
from app.canales.telegram.bot import ErrorTelegram, TelegramAPI


class NotificadorTelegram:
    nombre = "telegram"

    def __init__(self, telegram: TelegramAPI) -> None:
        self.telegram = telegram
        self._usuario: str | None = None
        self._candado = threading.Lock()

    def enviar(self, destino: str, texto: str) -> None:
        try:
            self.telegram.enviar_mensaje(int(destino), texto)
        except (ErrorTelegram, ValueError) as exc:
            raise ErrorNotificacion(f"Telegram: {exc}") from None

    def enlace_vinculo(self, codigo: str) -> str | None:
        with self._candado:
            if self._usuario is None:
                try:
                    self._usuario = self.telegram.usuario_bot()
                except ErrorTelegram:
                    return None
        return f"https://t.me/{self._usuario}?start={codigo}"
