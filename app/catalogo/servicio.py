"""Operaciones del catálogo. Cada cambio en un producto o política actualiza su índice."""

import json
import re
import unicodedata
import uuid
from dataclasses import dataclass, field
from decimal import Decimal, InvalidOperation
from pathlib import Path

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.datos.modelos import ImagenProducto, Negocio, Politica, Producto, Variante
from app.recuperacion.indexador import ETIQUETAS_POLITICA, Indexador
from app.vision.imagenes import ImagenInvalida, tipo_imagen

TIPOS_POLITICA = tuple(ETIQUETAS_POLITICA)
# Rutas fijas del panel (/panel/ingresar…): ningún negocio puede usarlas como slug.
SLUGS_RESERVADOS = {"ingresar", "registro", "salir"}
# Nombre de una foto pendiente (subida para proponer un producto, aún sin guardar).
PATRON_PENDIENTE = re.compile(r"[0-9a-f]{32}\.(jpg|png|webp)")


class ErrorValidacion(ValueError):
    """Dato inválido ingresado en el panel; el mensaje se muestra al dueño del negocio."""


@dataclass
class DatosVariante:
    talla: str = ""
    color: str = ""
    stock: int = 0
    precio: Decimal | None = None


@dataclass
class DatosProducto:
    nombre: str
    precio: Decimal
    descripcion: str = ""
    categoria: str = ""
    atributos: dict[str, str] = field(default_factory=dict)
    variantes: list[DatosVariante] = field(default_factory=list)


def leer_precio(texto: str, campo: str = "precio", opcional: bool = False) -> Decimal | None:
    texto = (texto or "").strip().replace("S/", "").replace(",", ".").strip()
    if not texto:
        if opcional:
            return None
        raise ErrorValidacion(f"Falta el {campo}.")
    try:
        valor = Decimal(texto)
    except InvalidOperation as exc:
        raise ErrorValidacion(f"El {campo} «{texto}» no es un número.") from exc
    if valor < 0 or valor >= Decimal("100000000"):
        raise ErrorValidacion(f"El {campo} debe estar entre 0 y 99 999 999.")
    return valor.quantize(Decimal("0.01"))


def _centimos(valor: Decimal) -> Decimal:
    # Igual que Numeric(10, 2): el objeto en memoria vale lo mismo que la fila guardada.
    return Decimal(valor).quantize(Decimal("0.01"))


def leer_stock(texto: str) -> int:
    texto = (texto or "").strip() or "0"
    if not texto.isdigit():
        raise ErrorValidacion(f"El stock «{texto}» debe ser un número entero, 0 o mayor.")
    return int(texto)


def leer_atributos(texto: str) -> dict[str, str]:
    """Una línea por atributo, con el formato «nombre: valor»."""
    atributos = {}
    for linea in (texto or "").splitlines():
        if not linea.strip():
            continue
        if ":" not in linea:
            raise ErrorValidacion(
                f"El atributo «{linea.strip()}» debe tener la forma nombre: valor."
            )
        clave, valor = (x.strip() for x in linea.split(":", 1))
        if clave and valor:
            atributos[clave] = valor
    return atributos


def generar_slug(nombre: str) -> str:
    ascii_ = unicodedata.normalize("NFKD", nombre.lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", ascii_).strip("-")[:50] or "negocio"


class ServicioCatalogo:
    def __init__(self, indexador: Indexador, dir_medios: Path) -> None:
        self.indexador = indexador
        self.dir_medios = Path(dir_medios)

    # Negocio -----------------------------------------------------------------------------
    def crear_negocio(self, sesion: Session, nombre: str, tono: str = "") -> Negocio:
        nombre = nombre.strip()
        if not nombre:
            raise ErrorValidacion("Falta el nombre del negocio.")
        base = slug = generar_slug(nombre)
        n = 2
        while (
            slug in SLUGS_RESERVADOS
            or sesion.scalar(select(Negocio.id).where(Negocio.slug == slug)) is not None
        ):
            slug, n = f"{base}-{n}", n + 1
        negocio = Negocio(nombre=nombre, slug=slug, tono=tono.strip())
        sesion.add(negocio)
        sesion.flush()
        return negocio

    @staticmethod
    def actualizar_nombre(negocio: Negocio, nombre: str) -> None:
        """Cambia el nombre visible; el slug (la dirección del chat) se mantiene."""
        nombre = nombre.strip()
        if not nombre:
            raise ErrorValidacion("Falta el nombre del negocio.")
        negocio.nombre = nombre[:120]

    @staticmethod
    def actualizar_tono(negocio: Negocio, tono: str) -> None:
        negocio.tono = tono.strip()

    # Productos ---------------------------------------------------------------------------
    def guardar_producto(
        self,
        sesion: Session,
        negocio: Negocio,
        datos: DatosProducto,
        producto_id: int | None = None,
    ) -> Producto:
        if not datos.nombre.strip():
            raise ErrorValidacion("Falta el nombre del producto.")
        if producto_id is None:
            producto = Producto(negocio_id=negocio.id)
            sesion.add(producto)
        else:
            producto = self.obtener_producto(sesion, negocio, producto_id)
        producto.nombre = datos.nombre.strip()
        producto.descripcion = datos.descripcion.strip()
        producto.categoria = datos.categoria.strip()
        producto.precio = _centimos(datos.precio)
        producto.atributos = dict(datos.atributos)
        producto.variantes = [
            Variante(
                talla=v.talla.strip(),
                color=v.color.strip(),
                stock=v.stock,
                precio=None if v.precio is None else _centimos(v.precio),
            )
            for v in datos.variantes
            if v.talla.strip() or v.color.strip()
        ]
        sesion.flush()
        self.indexador.indexar_producto(sesion, producto)
        return producto

    @staticmethod
    def obtener_producto(sesion: Session, negocio: Negocio, producto_id: int) -> Producto:
        producto = sesion.get(Producto, producto_id)
        if producto is None or producto.negocio_id != negocio.id:
            raise LookupError(f"Producto {producto_id} no encontrado")
        return producto

    def eliminar_producto(self, sesion: Session, negocio: Negocio, producto_id: int) -> None:
        producto = self.obtener_producto(sesion, negocio, producto_id)
        for imagen in producto.imagenes:
            (self.dir_medios / imagen.ruta).unlink(missing_ok=True)
            self.indexador.eliminar(sesion, "imagen", imagen.id)
        self.indexador.eliminar(sesion, "producto", producto.id)
        sesion.delete(producto)

    def agregar_imagen(
        self, sesion: Session, negocio: Negocio, producto_id: int, contenido: bytes
    ) -> ImagenProducto:
        producto = self.obtener_producto(sesion, negocio, producto_id)
        try:
            tipo_mime, extension = tipo_imagen(contenido)
        except ImagenInvalida as exc:
            raise ErrorValidacion(str(exc)) from exc
        ruta = f"{negocio.id}/{uuid.uuid4().hex}.{extension}"
        destino = self.dir_medios / ruta
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_bytes(contenido)
        imagen = ImagenProducto(producto=producto, ruta=ruta, tipo_mime=tipo_mime)
        sesion.add(imagen)
        sesion.flush()
        self.indexador.indexar_imagen(sesion, negocio.id, imagen, contenido)
        return imagen

    # Fotos pendientes (producto creado desde una foto) -----------------------------------
    def _ruta_pendiente(self, negocio: Negocio, nombre: str) -> Path:
        if not PATRON_PENDIENTE.fullmatch(nombre):
            raise ErrorValidacion("La foto pendiente no es válida; vuelve a subirla.")
        return self.dir_medios / "pendientes" / str(negocio.id) / nombre

    def guardar_pendiente(self, negocio: Negocio, contenido: bytes) -> str:
        """Guarda la foto mientras el dueño revisa la propuesta; devuelve su nombre."""
        try:
            _, extension = tipo_imagen(contenido)
        except ImagenInvalida as exc:
            raise ErrorValidacion(str(exc)) from exc
        nombre = f"{uuid.uuid4().hex}.{extension}"
        destino = self._ruta_pendiente(negocio, nombre)
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_bytes(contenido)
        return nombre

    def url_pendiente(self, negocio: Negocio, nombre: str) -> str:
        self._ruta_pendiente(negocio, nombre)
        return f"/medios/pendientes/{negocio.id}/{nombre}"

    def adjuntar_pendiente(
        self, sesion: Session, negocio: Negocio, producto_id: int, nombre: str
    ) -> ImagenProducto | None:
        """Pasa la foto pendiente al producto ya guardado (y la indexa)."""
        archivo = self._ruta_pendiente(negocio, nombre)
        if not archivo.exists():
            return None
        imagen = self.agregar_imagen(sesion, negocio, producto_id, archivo.read_bytes())
        archivo.unlink()
        self._ruta_propuesta(negocio, nombre).unlink(missing_ok=True)
        return imagen

    # Propuestas en lote (varias fotos a la vez) -----------------------------------------
    def _ruta_propuesta(self, negocio: Negocio, nombre: str) -> Path:
        foto = self._ruta_pendiente(negocio, nombre)
        return foto.with_name(foto.name + ".json")

    def guardar_propuesta(self, negocio: Negocio, nombre: str, datos: dict) -> None:
        """Guarda junto a la foto pendiente lo que propuso la IA, hasta que el dueño la revise."""
        self._ruta_propuesta(negocio, nombre).write_text(
            json.dumps(datos, ensure_ascii=False), encoding="utf-8"
        )

    def propuestas(self, negocio: Negocio) -> list[dict]:
        """Fotos subidas en lote que esperan revisión, de la más antigua a la más reciente."""
        carpeta = self.dir_medios / "pendientes" / str(negocio.id)
        if not carpeta.is_dir():
            return []
        resultado = []
        for ruta in sorted(carpeta.glob("*.json"), key=lambda r: (r.stat().st_mtime, r.name)):
            nombre = ruta.name.removesuffix(".json")
            if not PATRON_PENDIENTE.fullmatch(nombre) or not (carpeta / nombre).exists():
                continue
            datos = json.loads(ruta.read_text(encoding="utf-8"))
            resultado.append({**datos, "foto": nombre, "url": self.url_pendiente(negocio, nombre)})
        return resultado

    def propuesta(self, negocio: Negocio, nombre: str) -> dict | None:
        ruta = self._ruta_propuesta(negocio, nombre)
        if not ruta.exists():
            return None
        return json.loads(ruta.read_text(encoding="utf-8"))

    def descartar_pendiente(self, negocio: Negocio, nombre: str) -> None:
        self._ruta_pendiente(negocio, nombre).unlink(missing_ok=True)
        self._ruta_propuesta(negocio, nombre).unlink(missing_ok=True)

    def eliminar_imagen(self, sesion: Session, negocio: Negocio, imagen_id: int) -> int:
        """Elimina la imagen y devuelve el id de su producto."""
        imagen = sesion.get(ImagenProducto, imagen_id)
        if imagen is None or imagen.producto.negocio_id != negocio.id:
            raise LookupError(f"Imagen {imagen_id} no encontrada")
        (self.dir_medios / imagen.ruta).unlink(missing_ok=True)
        self.indexador.eliminar(sesion, "imagen", imagen.id)
        producto_id = imagen.producto_id
        sesion.delete(imagen)
        return producto_id

    # Políticas ---------------------------------------------------------------------------
    def guardar_politica(self, sesion: Session, negocio: Negocio, tipo: str, texto: str) -> None:
        """Crea, actualiza o (con texto vacío) elimina la política de ese tipo."""
        if tipo not in TIPOS_POLITICA:
            raise ErrorValidacion(f"Tipo de política desconocido: {tipo}")
        politica = next((p for p in negocio.politicas if p.tipo == tipo), None)
        texto = texto.strip()
        if not texto:
            if politica is not None:
                self.indexador.eliminar(sesion, "politica", politica.id)
                negocio.politicas.remove(politica)
            return
        if politica is None:
            politica = Politica(tipo=tipo, texto=texto)
            negocio.politicas.append(politica)
        else:
            politica.texto = texto
        sesion.flush()
        self.indexador.indexar_politica(sesion, politica)
