"""Inicia el bot de Telegram: `python -m app.canales.telegram`.

Variables de entorno: TELEGRAM_BOT_TOKEN (de @BotFather), TELEGRAM_NEGOCIO (slug del negocio
que atiende el bot) y VENDE_API_URL (dirección de la aplicación web).
"""

import logging
import os
import sys
import time

import httpx

from app.canales.telegram.bot import Bot, ClienteVende, TelegramAPI

log = logging.getLogger("app.canales.telegram")


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    # httpx registra cada URL, y las de Telegram incluyen el token.
    logging.getLogger("httpx").setLevel(logging.WARNING)

    token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
    if not token:
        log.error("Falta TELEGRAM_BOT_TOKEN en .env; el bot no se inicia.")
        sys.exit(0)
    slug = os.environ.get("TELEGRAM_NEGOCIO", "moda-demo")
    url = os.environ.get("VENDE_API_URL", "http://localhost:8000")
    # Una respuesta con foto puede tardar varios segundos (análisis + generación).
    vende = ClienteVende(slug, httpx.Client(base_url=url, timeout=120))

    # La aplicación tarda en arrancar mientras carga los modelos de embeddings.
    while True:
        try:
            bot = Bot(TelegramAPI(token), vende, clave_seudonimo=token)
            break
        except httpx.HTTPStatusError as exc:
            if exc.response.status_code == 404:
                log.error("El negocio «%s» no existe (TELEGRAM_NEGOCIO).", slug)
                sys.exit(1)
            raise
        except httpx.TransportError:
            log.info("Esperando a la aplicación en %s…", url)
            time.sleep(5)
    bot.ejecutar()


if __name__ == "__main__":
    main()
