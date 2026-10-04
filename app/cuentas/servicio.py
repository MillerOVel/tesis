"""Registro de dueños, verificación de contraseñas y sesiones del panel.

Contraseñas con scrypt (biblioteca estándar, función de derivación de memoria dura). La cookie
lleva un token aleatorio; la base guarda solo su SHA-256, así una copia de la base no sirve para
entrar.
"""

import base64
import hashlib
import hmac
import re
import secrets
from datetime import UTC, datetime, timedelta

from sqlalchemy import delete, select
from sqlalchemy.orm import Session

from app.catalogo.servicio import ErrorValidacion, ServicioCatalogo
from app.datos.modelos import Negocio, SesionPanel, Usuario

# Parámetros de scrypt: n = 2^14, r = 8, p = 1 (≈ 16 MB y decenas de ms por verificación).
SCRYPT_N, SCRYPT_R, SCRYPT_P = 2**14, 8, 1
LARGO_MIN_CLAVE = 8
DURACION_SESION = timedelta(days=7)
PATRON_USUARIO = re.compile(r"[a-z0-9._@+-]{3,60}")


def hashear_clave(clave: str) -> str:
    sal = secrets.token_bytes(16)
    derivada = hashlib.scrypt(clave.encode(), salt=sal, n=SCRYPT_N, r=SCRYPT_R, p=SCRYPT_P)
    b64 = base64.b64encode
    return f"scrypt${SCRYPT_N}${SCRYPT_R}${SCRYPT_P}${b64(sal).decode()}${b64(derivada).decode()}"


def verificar_clave(clave: str, guardada: str) -> bool:
    try:
        algoritmo, n, r, p, sal, esperada = guardada.split("$")
        if algoritmo != "scrypt":
            return False
        derivada = hashlib.scrypt(
            clave.encode(), salt=base64.b64decode(sal), n=int(n), r=int(r), p=int(p)
        )
    except ValueError:
        return False
    return hmac.compare_digest(derivada, base64.b64decode(esperada))


# Se calcula una vez: verificar contra él cuando el usuario no existe iguala los tiempos.
_HASH_SENUELO = hashear_clave(secrets.token_urlsafe(16))


def normalizar_usuario(usuario: str) -> str:
    return (usuario or "").strip().lower()


def validar_credenciales(usuario: str, clave: str, confirmacion: str) -> str:
    usuario = normalizar_usuario(usuario)
    if not PATRON_USUARIO.fullmatch(usuario):
        raise ErrorValidacion(
            "El usuario debe tener de 3 a 60 caracteres: letras, números, punto, guion o @ "
            "(por ejemplo, tu correo)."
        )
    if len(clave) < LARGO_MIN_CLAVE:
        raise ErrorValidacion(f"La contraseña debe tener al menos {LARGO_MIN_CLAVE} caracteres.")
    if clave != confirmacion:
        raise ErrorValidacion("Las contraseñas no coinciden.")
    return usuario


def crear_usuario(sesion: Session, negocio: Negocio, usuario: str, clave: str) -> Usuario:
    usuario = validar_credenciales(usuario, clave, clave)
    if sesion.scalar(select(Usuario.id).where(Usuario.usuario == usuario)) is not None:
        raise ErrorValidacion("Ese usuario ya está registrado; elige otro o ingresa.")
    cuenta = Usuario(negocio_id=negocio.id, usuario=usuario, clave_hash=hashear_clave(clave))
    sesion.add(cuenta)
    sesion.flush()
    return cuenta


def registrar(
    sesion: Session,
    catalogo: ServicioCatalogo,
    nombre_negocio: str,
    usuario: str,
    clave: str,
    confirmacion: str,
) -> Usuario:
    """Crea el negocio y la cuenta de su dueño (registro abierto desde el panel)."""
    usuario = validar_credenciales(usuario, clave, confirmacion)
    negocio = catalogo.crear_negocio(sesion, nombre_negocio)
    return crear_usuario(sesion, negocio, usuario, clave)


def autenticar(sesion: Session, usuario: str, clave: str) -> Usuario | None:
    cuenta = sesion.scalar(select(Usuario).where(Usuario.usuario == normalizar_usuario(usuario)))
    if cuenta is None:
        verificar_clave(clave, _HASH_SENUELO)
        return None
    return cuenta if verificar_clave(clave, cuenta.clave_hash) else None


def _hash_token(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()


def _ahora() -> datetime:
    return datetime.now(UTC)


def _con_zona(momento: datetime) -> datetime:
    # SQLite devuelve fechas sin zona horaria; se guardaron en UTC.
    return momento if momento.tzinfo else momento.replace(tzinfo=UTC)


def abrir_sesion(sesion: Session, cuenta: Usuario) -> str:
    """Crea la sesión y devuelve el token para la cookie. Limpia las sesiones vencidas."""
    ahora = _ahora()
    sesion.execute(delete(SesionPanel).where(SesionPanel.expira_en < ahora))
    token = secrets.token_urlsafe(32)
    sesion.add(
        SesionPanel(
            token_hash=_hash_token(token),
            usuario_id=cuenta.id,
            csrf=secrets.token_urlsafe(32),
            creada_en=ahora,
            expira_en=ahora + DURACION_SESION,
        )
    )
    sesion.flush()
    return token


def sesion_vigente(sesion: Session, token: str | None) -> SesionPanel | None:
    if not token:
        return None
    abierta = sesion.get(SesionPanel, _hash_token(token))
    if abierta is None or _con_zona(abierta.expira_en) <= _ahora():
        return None
    return abierta


def cerrar_sesion(sesion: Session, token: str | None) -> None:
    if token:
        sesion.execute(delete(SesionPanel).where(SesionPanel.token_hash == _hash_token(token)))


def csrf_valido(abierta: SesionPanel, enviado: str | None) -> bool:
    return bool(enviado) and hmac.compare_digest(abierta.csrf, enviado)
