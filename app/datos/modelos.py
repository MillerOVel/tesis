"""Modelo de datos: negocio y catálogo, conversaciones y registro de métricas por respuesta.

Todo dato del catálogo pertenece a un negocio; las consultas siempre filtran por `negocio_id`.
"""

import uuid
from datetime import UTC, datetime
from decimal import Decimal

from pgvector.sqlalchemy import Vector
from sqlalchemy import (
    JSON,
    Boolean,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    Numeric,
    String,
    Text,
    UniqueConstraint,
)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy.types import TypeDecorator


def _ahora() -> datetime:
    return datetime.now(UTC)


def _uuid() -> str:
    return str(uuid.uuid4())


class Base(DeclarativeBase):
    pass


class VectorPortable(TypeDecorator):
    """`vector` de pgvector en Postgres; JSON en otras bases (SQLite de las pruebas locales).

    Sin dimensión fija: permite guardar vectores de distintos modelos de embeddings (p. ej.,
    E5 base y small) para compararlos; cada fila indica su modelo.
    """

    impl = JSON
    cache_ok = True

    def load_dialect_impl(self, dialect):
        if dialect.name == "postgresql":
            return dialect.type_descriptor(Vector())
        return dialect.type_descriptor(JSON())

    def process_result_value(self, value, dialect):
        return None if value is None else [float(x) for x in value]


class Negocio(Base):
    __tablename__ = "negocio"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    # Identificador en la URL del chat y del panel.
    slug: Mapped[str] = mapped_column(String(60), unique=True)
    nombre: Mapped[str] = mapped_column(String(120))
    # Tono de comunicación configurado por el dueño (texto libre).
    tono: Mapped[str] = mapped_column(Text, default="")
    # WhatsApp del negocio para cerrar ventas (solo dígitos, con código de país: 51987654321).
    whatsapp: Mapped[str | None] = mapped_column(String(15))
    # Chat de Telegram del dueño que recibe los avisos; lo registra el dueño con un código de
    # un solo uso que genera el panel (se guarda su SHA-256, nunca el código).
    telegram_dueno: Mapped[str | None] = mapped_column(String(32))
    vinculo_hash: Mapped[str | None] = mapped_column(String(64))
    vinculo_expira: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    creado_en: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_ahora)

    productos: Mapped[list["Producto"]] = relationship(
        back_populates="negocio", cascade="all, delete-orphan", order_by="Producto.id"
    )
    politicas: Mapped[list["Politica"]] = relationship(
        back_populates="negocio", cascade="all, delete-orphan", order_by="Politica.id"
    )


class Usuario(Base):
    """Cuenta del dueño en el panel: un usuario por negocio."""

    __tablename__ = "usuario"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    negocio_id: Mapped[int] = mapped_column(ForeignKey("negocio.id"), unique=True)
    # En minúsculas: correo o nombre de usuario.
    usuario: Mapped[str] = mapped_column(String(60), unique=True)
    # scrypt$n$r$p$sal$hash (sal y hash en base64); nunca la contraseña.
    clave_hash: Mapped[str] = mapped_column(String(255))
    creado_en: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_ahora)

    negocio: Mapped[Negocio] = relationship()


class SesionPanel(Base):
    """Sesión abierta en el panel. La cookie lleva el token; aquí solo se guarda su SHA-256."""

    __tablename__ = "sesion_panel"

    token_hash: Mapped[str] = mapped_column(String(64), primary_key=True)
    usuario_id: Mapped[int] = mapped_column(ForeignKey("usuario.id"), index=True)
    # Token de los formularios (protección CSRF), uno por sesión.
    csrf: Mapped[str] = mapped_column(String(64))
    creada_en: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_ahora)
    expira_en: Mapped[datetime] = mapped_column(DateTime(timezone=True))

    usuario: Mapped[Usuario] = relationship()


class Producto(Base):
    __tablename__ = "producto"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    negocio_id: Mapped[int] = mapped_column(ForeignKey("negocio.id"), index=True)
    nombre: Mapped[str] = mapped_column(String(160))
    descripcion: Mapped[str] = mapped_column(Text, default="")
    categoria: Mapped[str] = mapped_column(String(80), default="")
    # Precio base en soles; una variante puede tener precio propio.
    precio: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    # Atributos libres: material, estilo, temporada, etc.
    atributos: Mapped[dict] = mapped_column(JSON, default=dict)
    actualizado_en: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=_ahora, onupdate=_ahora
    )

    negocio: Mapped[Negocio] = relationship(back_populates="productos")
    variantes: Mapped[list["Variante"]] = relationship(
        back_populates="producto", cascade="all, delete-orphan", order_by="Variante.id"
    )
    imagenes: Mapped[list["ImagenProducto"]] = relationship(
        back_populates="producto", cascade="all, delete-orphan", order_by="ImagenProducto.id"
    )


class Variante(Base):
    __tablename__ = "variante"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    producto_id: Mapped[int] = mapped_column(ForeignKey("producto.id"), index=True)
    talla: Mapped[str] = mapped_column(String(20), default="")
    color: Mapped[str] = mapped_column(String(40), default="")
    stock: Mapped[int] = mapped_column(Integer, default=0)
    # Nulo: usa el precio del producto.
    precio: Mapped[Decimal | None] = mapped_column(Numeric(10, 2))

    producto: Mapped[Producto] = relationship(back_populates="variantes")

    @property
    def precio_efectivo(self) -> Decimal:
        return self.precio if self.precio is not None else self.producto.precio


class ImagenProducto(Base):
    __tablename__ = "imagen_producto"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    producto_id: Mapped[int] = mapped_column(ForeignKey("producto.id"), index=True)
    # Ruta relativa a la carpeta de medios (fuera del repositorio).
    ruta: Mapped[str] = mapped_column(String(255))
    tipo_mime: Mapped[str] = mapped_column(String(40))
    creado_en: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_ahora)

    producto: Mapped[Producto] = relationship(back_populates="imagenes")


class Politica(Base):
    """Política del negocio: envío, horario, pagos, cambios u otra."""

    __tablename__ = "politica"
    __table_args__ = (UniqueConstraint("negocio_id", "tipo"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    negocio_id: Mapped[int] = mapped_column(ForeignKey("negocio.id"), index=True)
    tipo: Mapped[str] = mapped_column(String(30))
    texto: Mapped[str] = mapped_column(Text)

    negocio: Mapped[Negocio] = relationship(back_populates="politicas")


class FragmentoIndexado(Base):
    """Texto indexado para la recuperación (un producto o una política) y su embedding.

    Solo contiene datos descriptivos: precio y stock se leen de la base al responder.
    """

    __tablename__ = "fragmento_indexado"
    __table_args__ = (UniqueConstraint("tipo", "ref_id", "modelo"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    negocio_id: Mapped[int] = mapped_column(ForeignKey("negocio.id"), index=True)
    # "producto" o "politica"; ref_id es el id de esa fila.
    tipo: Mapped[str] = mapped_column(String(20))
    ref_id: Mapped[int] = mapped_column(Integer)
    modelo: Mapped[str] = mapped_column(String(120))
    texto: Mapped[str] = mapped_column(Text)
    vector: Mapped[list[float]] = mapped_column(VectorPortable())
    actualizado_en: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=_ahora, onupdate=_ahora
    )


class Conversacion(Base):
    __tablename__ = "conversacion"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid)
    # Nulo solo en conversaciones del sprint 0, anteriores al catálogo.
    negocio_id: Mapped[int | None] = mapped_column(ForeignKey("negocio.id"), index=True)
    canal: Mapped[str] = mapped_column(String(20))
    # Identificador seudonimizado del chat en el canal (p. ej., hash del chat de Telegram);
    # nulo en el chat web, que lleva el id de la conversación en la página.
    ref_externa: Mapped[str | None] = mapped_column(String(64), index=True)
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
    tiene_imagen: Mapped[bool] = mapped_column(Boolean, default=False, server_default="false")
    # Foto del cliente en la carpeta de medios (nulo si no se guardan las fotos de clientes).
    imagen_ruta: Mapped[str | None] = mapped_column(String(255))
    # Productos cuyas fotos acompañaron la respuesta del agente (ids, en orden).
    productos_mostrados: Mapped[list | None] = mapped_column(JSON(none_as_null=True))
    creado_en: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_ahora)

    conversacion: Mapped[Conversacion] = relationship(back_populates="mensajes")


class Aviso(Base):
    """Aviso al dueño: el agente derivó la conversación (intención de compra o consulta que no
    pudo resolver). Hay a lo más uno pendiente por conversación."""

    __tablename__ = "aviso"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    negocio_id: Mapped[int] = mapped_column(ForeignKey("negocio.id"), index=True)
    conversacion_id: Mapped[str] = mapped_column(ForeignKey("conversacion.id"), index=True)
    # "compra" o "consulta"
    motivo: Mapped[str] = mapped_column(String(20))
    # Resumen escrito por el modelo para el dueño (producto, talla, color, cantidad).
    resumen: Mapped[str] = mapped_column(Text, default="")
    # Código corto que el cliente menciona al escribir al WhatsApp del negocio.
    codigo: Mapped[str] = mapped_column(String(8))
    canal: Mapped[str] = mapped_column(String(20))
    # "pendiente" o "atendido"
    estado: Mapped[str] = mapped_column(String(12), default="pendiente", index=True)
    creado_en: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_ahora)
    actualizado_en: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=_ahora, onupdate=_ahora
    )
    # Envío al dueño: fecha de envío o motivo por el que no se envió.
    enviado_en: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    detalle_envio: Mapped[str | None] = mapped_column(String(200))
    # Cuándo lo atendió el dueño y, en una compra, si la venta se concretó ("vendida" o
    # "no_vendida"; nulo si no lo indicó).
    atendido_en: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    resultado_venta: Mapped[str | None] = mapped_column(String(12))
    # Productos cuyas fotos vio el cliente en la conversación (ids, en orden).
    productos: Mapped[list | None] = mapped_column(JSON(none_as_null=True))

    conversacion: Mapped[Conversacion] = relationship()


class ClicWhatsapp(Base):
    """Clic en un enlace al WhatsApp del negocio (catálogo web o aviso). No guarda datos del
    cliente: solo de dónde vino el clic, para medir el último paso del embudo de venta."""

    __tablename__ = "clic_whatsapp"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    negocio_id: Mapped[int] = mapped_column(ForeignKey("negocio.id"), index=True)
    # "catalogo" (botón de la cabecera), "producto" (pedir una prenda) o "aviso" (derivación)
    origen: Mapped[str] = mapped_column(String(20))
    # Sin clave foránea: el clic se conserva aunque el producto se elimine después.
    producto_id: Mapped[int | None] = mapped_column(Integer)
    aviso_id: Mapped[int | None] = mapped_column(ForeignKey("aviso.id"))
    creado_en: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_ahora)


class RegistroRespuesta(Base):
    """Una fila por respuesta del agente. Alimenta D1.3 (tiempo) y D1.5 (costo)."""

    __tablename__ = "registro_respuesta"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    conversacion_id: Mapped[str] = mapped_column(ForeignKey("conversacion.id"), index=True)
    negocio_id: Mapped[int | None] = mapped_column(ForeignKey("negocio.id"), index=True)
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

    # Tokens de todas las llamadas al modelo (generación + análisis de imagen).
    # tokens_salida incluye tokens_razonamiento (se cobran como salida).
    tokens_entrada: Mapped[int] = mapped_column(Integer, default=0)
    tokens_salida: Mapped[int] = mapped_column(Integer, default=0)
    tokens_razonamiento: Mapped[int] = mapped_column(Integer, default=0)
    # Parte de los tokens anteriores que corresponde al análisis de la imagen.
    tokens_entrada_vision: Mapped[int] = mapped_column(Integer, default=0, server_default="0")
    tokens_salida_vision: Mapped[int] = mapped_column(Integer, default=0, server_default="0")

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
    # Consulta con foto del cliente (D3.2) y estrategia aplicada (nula si no se usó visión).
    tiene_imagen: Mapped[bool] = mapped_column(Boolean, default=False, server_default="false")
    estrategia_vision: Mapped[str | None] = mapped_column(String(20))
    # Descripción de la foto, productos de cada ruta (texto, clip) y errores de visión.
    vision_detalle: Mapped[dict | None] = mapped_column(JSON)
    # Recuperación: modelo de embeddings y fragmentos entregados al modelo
    # ([{"tipo", "ref_id", "puntaje"}]); sirve para comparar con productos_esperados del corpus.
    modelo_embeddings: Mapped[str | None] = mapped_column(String(120))
    fragmentos_recuperados: Mapped[list | None] = mapped_column(JSON)
    huella_config: Mapped[str] = mapped_column(String(64), index=True)

    # Motivo de la derivación al dueño ("compra" o "consulta"); nulo si no se derivó.
    derivacion: Mapped[str | None] = mapped_column(String(20))

    # "ok" o "error"
    resultado: Mapped[str] = mapped_column(String(10))
    detalle_error: Mapped[str | None] = mapped_column(Text)
