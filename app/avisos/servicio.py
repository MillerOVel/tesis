"""Avisos al dueño: registro de la derivación, texto para el cliente, envío y vínculo del canal.

El envío al dueño corre en segundo plano, después de guardar la respuesta, para no sumar al
tiempo de respuesta del cliente (D1.3).
"""

import hashlib
import logging
import secrets
from concurrent.futures import Executor, ThreadPoolExecutor
from datetime import UTC, datetime, timedelta
from string import Template

from sqlalchemy import select
from sqlalchemy.orm import Session, sessionmaker

from app.avisos.base import ErrorNotificacion, Notificador, NotificadorNulo
from app.avisos.derivacion import Derivacion, enlace_whatsapp
from app.catalogo.publico import enlace_pedido
from app.config import ConfigDerivacion
from app.datos.modelos import Aviso, Mensaje, Negocio

log = logging.getLogger(__name__)

# Sin letras ni números que se confundan al dictarlos (O/0, I/1, L).
ALFABETO_CODIGO = "ABCDEFGHJKMNPQRSTUVWXYZ23456789"
LARGO_CODIGO = 5
DURACION_VINCULO = timedelta(minutes=30)
PREFIJO_VINCULO = "v_"

CANALES = {"web": "chat web", "telegram": "Telegram", "panel": "prueba del panel", "api": "API"}
TITULOS = {"compra": "🛒 Posible venta", "consulta": "💬 Consulta para ti"}


class _EnElActo(Executor):
    """Ejecutor que corre la tarea en el mismo hilo (pruebas y scripts)."""

    def submit(self, fn, /, *args, **kwargs):
        fn(*args, **kwargs)


def _hash(codigo: str) -> str:
    return hashlib.sha256(codigo.encode()).hexdigest()


def _con_zona(fecha: datetime) -> datetime:
    # SQLite devuelve fechas sin zona horaria; se guardaron en UTC.
    return fecha if fecha.tzinfo else fecha.replace(tzinfo=UTC)


def generar_codigo() -> str:
    return "".join(secrets.choice(ALFABETO_CODIGO) for _ in range(LARGO_CODIGO))


class ServicioAvisos:
    def __init__(
        self,
        config: ConfigDerivacion,
        sesiones: sessionmaker,
        notificador: Notificador | None = None,
        url_publica: str | None = None,
        ejecutor: Executor | None = None,
    ) -> None:
        self.config = config
        self.sesiones = sesiones
        self.notificador = notificador or NotificadorNulo()
        self.url_publica = (url_publica or "").rstrip("/") or None
        self.ejecutor = ejecutor or ThreadPoolExecutor(2, thread_name_prefix="avisos")

    @classmethod
    def en_el_acto(cls, config: ConfigDerivacion, sesiones: sessionmaker, **kwargs):
        """Variante que envía en el mismo hilo (sin hilos de fondo)."""
        return cls(config, sesiones, ejecutor=_EnElActo(), **kwargs)

    # Registro ---------------------------------------------------------------------------
    def registrar(
        self,
        sesion: Session,
        negocio: Negocio,
        conversacion_id: str,
        derivacion: Derivacion,
        canal: str,
        productos: tuple[int, ...] = (),
    ) -> tuple[Aviso, bool]:
        """Crea el aviso o actualiza el pendiente de la conversación (uno por conversación).

        `productos`: los que se muestran con foto en esta respuesta; el aviso guarda además los
        mostrados antes en la conversación. Devuelve el aviso y si hay que enviarlo al dueño:
        cuando es nuevo o cuando una consulta pasa a ser una compra. No hace commit.
        """
        vistos = self._productos_vistos(sesion, conversacion_id, productos)
        aviso = sesion.scalar(
            select(Aviso)
            .where(Aviso.conversacion_id == conversacion_id, Aviso.estado == "pendiente")
            .order_by(Aviso.id.desc())
            .limit(1)
        )
        if aviso is not None:
            escala = aviso.motivo == "consulta" and derivacion.motivo == "compra"
            if escala:
                aviso.motivo = "compra"
            if derivacion.resumen:
                aviso.resumen = derivacion.resumen
            aviso.productos = vistos or None
            aviso.actualizado_en = datetime.now(UTC)
            return aviso, escala
        aviso = Aviso(
            negocio_id=negocio.id,
            conversacion_id=conversacion_id,
            motivo=derivacion.motivo,
            resumen=derivacion.resumen,
            codigo=generar_codigo(),
            canal=canal,
            productos=vistos or None,
        )
        sesion.add(aviso)
        sesion.flush()
        return aviso, True

    @staticmethod
    def _productos_vistos(
        sesion: Session, conversacion_id: str, actuales: tuple[int, ...]
    ) -> list[int]:
        filas = sesion.scalars(
            select(Mensaje.productos_mostrados)
            .where(Mensaje.conversacion_id == conversacion_id, Mensaje.rol == "agente")
            .order_by(Mensaje.id)
        )
        vistos: list[int] = []
        for i in [i for ids in filas for i in ids or []] + list(actuales):
            if i not in vistos:
                vistos.append(i)
        return vistos

    def mensaje_cliente(self, negocio: Negocio, aviso: Aviso) -> str:
        """Texto que se agrega a la respuesta: cómo seguir con el negocio."""
        c = self.config
        datos = {"negocio": negocio.nombre, "codigo": aviso.codigo, "resumen": aviso.resumen}
        if not negocio.whatsapp:
            return Template(c.mensaje_sin_whatsapp).safe_substitute(datos)
        prellenado = Template(c.texto_whatsapp).safe_substitute(datos).strip()
        # Con URL pública, el enlace pasa por /ir/whatsapp para registrar el clic (Telegram y
        # el chat necesitan un enlace absoluto); sin ella, va directo a WhatsApp.
        enlace = (
            enlace_pedido(self.url_publica, negocio.slug, "aviso", aviso=aviso.codigo)
            if self.url_publica
            else enlace_whatsapp(negocio.whatsapp, prellenado)
        )
        plantilla = c.mensaje_compra if aviso.motivo == "compra" else c.mensaje_consulta
        return Template(plantilla).safe_substitute(datos, enlace=enlace)

    # Envío al dueño ---------------------------------------------------------------------
    def enviar_en_segundo_plano(self, aviso_id: int, canal: str) -> None:
        if canal in self.config.canales_sin_envio:
            return
        self.ejecutor.submit(self.enviar, aviso_id)

    def enviar(self, aviso_id: int) -> bool:
        """Envía el aviso al canal que vinculó el dueño. Nunca lanza: anota el resultado."""
        with self.sesiones() as sesion:
            aviso = sesion.get(Aviso, aviso_id)
            if aviso is None:
                return False
            negocio = sesion.get(Negocio, aviso.negocio_id)
            enviado = False
            if not negocio.telegram_dueno:
                aviso.detalle_envio = "El dueño no vinculó un canal de avisos"
            else:
                try:
                    texto = self.texto_dueno(negocio, aviso)
                    self.notificador.enviar(negocio.telegram_dueno, texto)
                    aviso.enviado_en = datetime.now(UTC)
                    aviso.detalle_envio = None
                    enviado = True
                except ErrorNotificacion as exc:
                    aviso.detalle_envio = str(exc)[:200]
                except Exception as exc:  # el aviso queda en el panel aunque falle el envío
                    log.error("Falla al enviar un aviso: %s", type(exc).__name__)
                    aviso.detalle_envio = f"Falla al enviar: {type(exc).__name__}"
            sesion.commit()
            return enviado

    def url_conversacion(self, negocio: Negocio, aviso: Aviso) -> str:
        ruta = f"/panel/{negocio.slug}/conversaciones/{aviso.conversacion_id}"
        return f"{self.url_publica}{ruta}" if self.url_publica else ruta

    def texto_dueno(self, negocio: Negocio, aviso: Aviso) -> str:
        lineas = [
            f"{TITULOS.get(aviso.motivo, 'Aviso')} en {negocio.nombre} · código {aviso.codigo}",
            aviso.resumen or "(sin resumen)",
            f"Canal: {CANALES.get(aviso.canal, aviso.canal)}",
        ]
        if self.url_publica:
            lineas.append(f"Ver la conversación: {self.url_conversacion(negocio, aviso)}")
        else:
            lineas.append("Revisa la conversación en la sección Avisos del panel.")
        return "\n".join(lineas)

    # Vínculo del canal del dueño --------------------------------------------------------
    @property
    def canal_disponible(self) -> bool:
        return not isinstance(self.notificador, NotificadorNulo)

    def generar_vinculo(self, negocio: Negocio) -> str | None:
        """Genera un código de un solo uso y devuelve el enlace para abrirlo en el canal.
        No hace commit. None si no hay canal de avisos."""
        if not self.canal_disponible:
            return None
        codigo = secrets.token_urlsafe(16)
        enlace = self.notificador.enlace_vinculo(PREFIJO_VINCULO + codigo)
        if enlace is None:
            return None
        negocio.vinculo_hash = _hash(codigo)
        negocio.vinculo_expira = datetime.now(UTC) + DURACION_VINCULO
        return enlace

    @staticmethod
    def vincular(sesion: Session, codigo: str, destino: str) -> Negocio | None:
        """Registra el chat del dueño si el código es válido y no venció. No hace commit."""
        codigo = codigo.removeprefix(PREFIJO_VINCULO).strip()
        if not codigo or not destino:
            return None
        negocio = sesion.scalar(select(Negocio).where(Negocio.vinculo_hash == _hash(codigo)))
        if negocio is None or negocio.vinculo_expira is None:
            return None
        if _con_zona(negocio.vinculo_expira) < datetime.now(UTC):
            return None
        negocio.telegram_dueno = destino[:32]
        negocio.vinculo_hash = None
        negocio.vinculo_expira = None
        return negocio

    @staticmethod
    def desvincular(negocio: Negocio) -> None:
        negocio.telegram_dueno = None
        negocio.vinculo_hash = None
        negocio.vinculo_expira = None
