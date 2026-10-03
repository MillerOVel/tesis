"""Modelo de datos mínimo del sprint 0: conversación, mensaje y registro de respuesta.

Catálogo, negocio, producto, variante e imagen se agregan en el sprint 1.
"""

import uuid
from datetime import UTC, datetime

from sqlalchemy import Boolean, DateTime, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


def _ahora() -> datetime:
    return datetime.now(UTC)


def _uuid() -> str:
    return str(uuid.uuid4())


class Base(DeclarativeBase):
    pass


class Conversacion(Base):
    __tablename__ = "conversacion"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid)
    canal: Mapped[str] = mapped_column(String(20))
    creada_en: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_ahora)

    mensajes: Mapped[list["Mensaje"]] = relationship(
        back_populates="conversacion", order_by="Mensaje.id"
    )


class Mensaje(Base):
    __tablename__ = "mensaje"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    conversacion_id: Mapped[str] = mapped_column(ForeignKey("conversacion.id"), index=True)
    # "cliente" o "agente"
    rol: Mapped[str] = mapped_column(String(10))
    texto: Mapped[str] = mapped_column(Text)
    creado_en: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_ahora)

    conversacion: Mapped[Conversacion] = relationship(back_populates="mensajes")


class RegistroRespuesta(Base):
    """Una fila por respuesta del agente. Alimenta D1.3 (tiempo) y D1.5 (costo)."""

    __tablename__ = "registro_respuesta"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    conversacion_id: Mapped[str] = mapped_column(ForeignKey("conversacion.id"), index=True)
    mensaje_cliente_id: Mapped[int] = mapped_column(ForeignKey("mensaje.id"))
    # Nulo si la respuesta falló.
    mensaje_agente_id: Mapped[int | None] = mapped_column(ForeignKey("mensaje.id"))
    canal: Mapped[str] = mapped_column(String(20))
    creado_en: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_ahora)

    # Tiempos en milisegundos (recepción → envío y desglose por etapa).
    t_total_ms: Mapped[float] = mapped_column(Float)
    t_imagen_ms: Mapped[float | None] = mapped_column(Float)
    t_recuperacion_ms: Mapped[float | None] = mapped_column(Float)
    t_generacion_ms: Mapped[float | None] = mapped_column(Float)

    # Tokens. tokens_salida incluye tokens_razonamiento (se cobran como salida).
    tokens_entrada: Mapped[int] = mapped_column(Integer, default=0)
    tokens_salida: Mapped[int] = mapped_column(Integer, default=0)
    tokens_razonamiento: Mapped[int] = mapped_column(Integer, default=0)

    costo_usd: Mapped[float] = mapped_column(Float, default=0.0)
    costo_pen: Mapped[float] = mapped_column(Float, default=0.0)
    pen_por_usd: Mapped[float] = mapped_column(Float)

    proveedor: Mapped[str] = mapped_column(String(30))
    modelo: Mapped[str] = mapped_column(String(80))
    # Versión configurada y versión que reportó la API en esta llamada.
    version_modelo: Mapped[str] = mapped_column(String(80))
    version_reportada: Mapped[str | None] = mapped_column(String(80))
    temperatura: Mapped[float] = mapped_column(Float)
    vision_habilitada: Mapped[bool] = mapped_column(Boolean)
    huella_config: Mapped[str] = mapped_column(String(64), index=True)

    # "ok" o "error"
    resultado: Mapped[str] = mapped_column(String(10))
    detalle_error: Mapped[str | None] = mapped_column(Text)
