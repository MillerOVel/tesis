"""Bot de Telegram de un negocio: lee mensajes por sondeo largo y responde con la API del PMV.

Solo atiende chats privados, texto y fotos. Si la respuesta trae productos, envía sus fotos
después del texto (un álbum si son varias). El id del chat de un cliente no sale del bot: la
API recibe un HMAC del id con el token como clave (seudonimización, Ley N.º 29733), que
identifica la conversación sin revelar quién es el cliente. La excepción es el dueño: al abrir el
enlace de vínculo del panel («/start v_…»), su chat se registra para recibir los avisos.
"""

import hashlib
import hmac
import json
import logging
import threading
import time
from concurrent.futures import ThreadPoolExecutor

import httpx

log = logging.getLogger(__name__)

URL_TELEGRAM = "https://api.telegram.org"
CANAL = "telegram"
TIPOS_IMAGEN = {"image/jpeg", "image/png", "image/webp"}
MAX_FOTO_BYTES = 5 * 1024 * 1024  # mismo límite que el chat web
MAX_TEXTO_TELEGRAM = 4096
MAX_LEYENDA_TELEGRAM = 1024

MENSAJE_BIENVENIDA = (
    "¡Hola! Soy el asistente de {nombre}. Pregúntame por productos, tallas, precios o envíos, "
    "o mándame una foto de lo que buscas."
)
MENSAJE_NO_SOPORTADO = "Por ahora solo puedo leer mensajes de texto y fotos."
MENSAJE_FOTO_GRANDE = "La foto pesa más de 5 MB. ¿Puedes enviarla como foto normal o más liviana?"
MENSAJE_FALLA = "Disculpa, en este momento no puedo responder. Inténtalo en unos minutos."
MENSAJE_VINCULADO = (
    "Listo. Te avisaré por aquí cuando un cliente de {nombre} quiera comprar o necesite "
    "hablar contigo."
)
MENSAJE_VINCULO_VENCIDO = (
    "El enlace venció o ya se usó. Genera uno nuevo en la sección Avisos del panel."
)
# Mismo prefijo que app.avisos.servicio.PREFIJO_VINCULO.
PREFIJO_VINCULO = "v_"


class ErrorTelegram(Exception):
    pass


class TelegramAPI:
    """Cliente mínimo de la API de bots. Los errores nunca incluyen la URL (lleva el token)."""

    def __init__(self, token: str, http: httpx.Client | None = None) -> None:
        self._base = f"{URL_TELEGRAM}/bot{token}"
        self._base_archivos = f"{URL_TELEGRAM}/file/bot{token}"
        # La lectura espera más que el sondeo largo (30 s).
        self.http = http or httpx.Client(timeout=httpx.Timeout(15, read=45))

    def _llamar(self, metodo: str, archivos: dict | None = None, **datos):
        try:
            if archivos:
                # multipart: los campos van como texto y los archivos aparte.
                campos = {k: v if isinstance(v, str) else json.dumps(v) for k, v in datos.items()}
                r = self.http.post(f"{self._base}/{metodo}", data=campos, files=archivos)
            else:
                r = self.http.post(f"{self._base}/{metodo}", json=datos)
            cuerpo = r.json()
        except (httpx.HTTPError, ValueError) as exc:
            raise ErrorTelegram(f"{metodo}: {type(exc).__name__}") from None
        if not cuerpo.get("ok"):
            raise ErrorTelegram(f"{metodo}: {cuerpo.get('description', 'error')}")
        return cuerpo["result"]

    def usuario_bot(self) -> str:
        """Nombre de usuario del bot (sin @), para armar enlaces t.me."""
        return self._llamar("getMe")["username"]

    def borrar_webhook(self) -> None:
        # Con un webhook activo, getUpdates falla (409).
        self._llamar("deleteWebhook")

    def actualizaciones(self, desde: int, espera_s: int = 30) -> list[dict]:
        return self._llamar(
            "getUpdates", offset=desde, timeout=espera_s, allowed_updates=["message"]
        )

    def enviar_mensaje(self, chat_id: int, texto: str) -> None:
        self._llamar("sendMessage", chat_id=chat_id, text=texto[:MAX_TEXTO_TELEGRAM])

    def enviar_fotos(self, chat_id: int, fotos: list[tuple[bytes, str]]) -> None:
        """Envía fotos (contenido y leyenda): una sola como foto; varias, como álbum."""
        if len(fotos) == 1:
            contenido, leyenda = fotos[0]
            self._llamar(
                "sendPhoto",
                {"photo": ("foto", contenido)},
                chat_id=chat_id,
                caption=leyenda[:MAX_LEYENDA_TELEGRAM],
            )
        elif fotos:
            media = [
                {"type": "photo", "media": f"attach://f{i}", "caption": ley[:MAX_LEYENDA_TELEGRAM]}
                for i, (_, ley) in enumerate(fotos[:10])
            ]
            archivos = {f"f{i}": (f"f{i}", c) for i, (c, _) in enumerate(fotos[:10])}
            self._llamar("sendMediaGroup", archivos, chat_id=chat_id, media=media)

    def escribiendo(self, chat_id: int) -> None:
        try:
            self._llamar("sendChatAction", chat_id=chat_id, action="typing")
        except ErrorTelegram:
            pass  # solo es el aviso "escribiendo…"

    def descargar(self, file_id: str) -> bytes:
        ruta = self._llamar("getFile", file_id=file_id)["file_path"]
        try:
            r = self.http.get(f"{self._base_archivos}/{ruta}")
            r.raise_for_status()
        except httpx.HTTPError as exc:
            raise ErrorTelegram(f"descarga: {type(exc).__name__}") from None
        return r.content


class ClienteVende:
    """Cliente de la API de mensajes del PMV (`/api/{slug}`)."""

    def __init__(self, slug: str, http: httpx.Client) -> None:
        self.slug = slug
        self.http = http

    def nombre_negocio(self) -> str:
        r = self.http.get(f"/api/{self.slug}")
        r.raise_for_status()
        return r.json()["nombre"]

    def reiniciar(self, ref: str) -> None:
        r = self.http.post(
            f"/api/{self.slug}/mensajes", data={"canal": CANAL, "ref_externa": ref, "nueva": "true"}
        )
        r.raise_for_status()

    def vincular_dueno(self, codigo: str, chat_id: int) -> str:
        """Registra este chat como el del dueño que generó el código en el panel."""
        r = self.http.post("/api/avisos/vincular", data={"codigo": codigo, "destino": chat_id})
        if r.status_code == 404:
            return MENSAJE_VINCULO_VENCIDO
        r.raise_for_status()
        return MENSAJE_VINCULADO.format(nombre=r.json()["negocio"])

    def responder(self, ref: str, texto: str, foto: bytes | None = None) -> dict:
        """Respuesta de la API: texto y productos cuyas fotos se envían después."""
        r = self.http.post(
            f"/api/{self.slug}/mensajes",
            data={"canal": CANAL, "ref_externa": ref, "texto": texto},
            files={"imagen": ("foto", foto, "application/octet-stream")} if foto else None,
        )
        if r.status_code == 422:
            # Mensaje para el cliente (p. ej., formato de foto no admitido).
            return {"texto": str(r.json().get("detail", MENSAJE_FALLA)), "productos": []}
        r.raise_for_status()
        return r.json()

    def foto(self, ruta: str) -> bytes:
        """Foto de un producto (ruta /medios/… de la respuesta)."""
        r = self.http.get(ruta)
        r.raise_for_status()
        return r.content


def leyenda(producto: dict) -> str:
    """Leyenda de la foto: nombre, precio y, si es absoluto, el enlace al catálogo web."""
    texto = f"{producto['nombre']} · {producto['precio']}"
    enlace = producto.get("enlace", "")
    return f"{texto}\n{enlace}" if enlace.startswith("http") else texto


def ref_chat(clave: str, chat_id: int) -> str:
    """Referencia seudonimizada del chat (HMAC-SHA256, 40 caracteres hexadecimales)."""
    return hmac.new(clave.encode(), f"telegram:{chat_id}".encode(), hashlib.sha256).hexdigest()[:40]


def _foto(mensaje: dict) -> tuple[str, int] | None:
    """file_id y tamaño de la foto del mensaje (la de mayor resolución), si la hay."""
    if mensaje.get("photo"):
        mayor = mensaje["photo"][-1]
        return mayor["file_id"], mayor.get("file_size", 0)
    documento = mensaje.get("document")
    if documento and documento.get("mime_type") in TIPOS_IMAGEN:
        return documento["file_id"], documento.get("file_size", 0)
    return None


class Bot:
    def __init__(
        self, telegram: TelegramAPI, vende: ClienteVende, clave_seudonimo: str, hilos: int = 8
    ) -> None:
        self.telegram = telegram
        self.vende = vende
        self.clave = clave_seudonimo
        self.nombre = vende.nombre_negocio()
        self._hilos = ThreadPoolExecutor(hilos, thread_name_prefix="telegram")
        self._candados: dict[int, threading.Lock] = {}
        self._candado_candados = threading.Lock()

    def procesar(self, actualizacion: dict) -> None:
        """Atiende un mensaje de Telegram. Nunca lanza: ante una falla avisa al cliente."""
        mensaje = actualizacion.get("message")
        if not mensaje or mensaje.get("chat", {}).get("type") != "private":
            return
        chat_id = mensaje["chat"]["id"]
        ref = ref_chat(self.clave, chat_id)
        texto = (mensaje.get("text") or mensaje.get("caption") or "").strip()
        try:
            if texto.startswith("/start"):
                carga = texto.removeprefix("/start").strip()
                if carga.startswith(PREFIJO_VINCULO):
                    self.telegram.enviar_mensaje(chat_id, self.vende.vincular_dueno(carga, chat_id))
                    return
                self.vende.reiniciar(ref)
                self.telegram.enviar_mensaje(chat_id, MENSAJE_BIENVENIDA.format(nombre=self.nombre))
                return
            foto = _foto(mensaje)
            if foto is None and not texto:
                self.telegram.enviar_mensaje(chat_id, MENSAJE_NO_SOPORTADO)
                return
            if foto is not None and foto[1] > MAX_FOTO_BYTES:
                self.telegram.enviar_mensaje(chat_id, MENSAJE_FOTO_GRANDE)
                return
            self.telegram.escribiendo(chat_id)
            contenido = self.telegram.descargar(foto[0]) if foto else None
            respuesta = self.vende.responder(ref, texto, contenido)
            self.telegram.enviar_mensaje(chat_id, respuesta["texto"])
            self._enviar_fotos(chat_id, respuesta.get("productos") or [])
        except Exception as exc:
            # Sin traza: los errores de httpx pueden incluir la URL con el token.
            log.error("Falla al atender un mensaje: %s: %s", type(exc).__name__, exc)
            try:
                self.telegram.enviar_mensaje(chat_id, MENSAJE_FALLA)
            except ErrorTelegram:
                pass

    def _enviar_fotos(self, chat_id: int, productos: list[dict]) -> None:
        """Fotos de los productos de la respuesta. El texto ya llegó: si fallan, solo se
        registra la falla (el cliente puede verlas en el catálogo web)."""
        if not productos:
            return
        try:
            self.telegram.escribiendo(chat_id)
            fotos = [(self.vende.foto(p["foto"]), leyenda(p)) for p in productos]
            self.telegram.enviar_fotos(chat_id, fotos)
        except Exception as exc:
            log.warning("No se enviaron las fotos: %s: %s", type(exc).__name__, exc)

    def _atender(self, actualizacion: dict) -> None:
        # Los mensajes de un mismo chat se responden en orden; chats distintos, en paralelo.
        chat_id = actualizacion.get("message", {}).get("chat", {}).get("id")
        with self._candado_candados:
            candado = self._candados.setdefault(chat_id, threading.Lock())
        with candado:
            self.procesar(actualizacion)

    def ejecutar(self, detener: threading.Event | None = None, espera_s: int = 30) -> None:
        detener = detener or threading.Event()
        self.telegram.borrar_webhook()
        desde = 0
        log.info("Bot de «%s» atendiendo en Telegram", self.nombre)
        while not detener.is_set():
            try:
                actualizaciones = self.telegram.actualizaciones(desde, espera_s)
            except ErrorTelegram as exc:
                log.warning("Falla al leer de Telegram (%s); reintento en 5 s", exc)
                time.sleep(5)
                continue
            for actualizacion in actualizaciones:
                desde = actualizacion["update_id"] + 1
                self._hilos.submit(self._atender, actualizacion)
        self._hilos.shutdown(wait=True)
