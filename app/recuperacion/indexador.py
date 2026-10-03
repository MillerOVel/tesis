"""Construye y mantiene el índice de recuperación del catálogo (tabla fragmento_indexado)."""

from collections.abc import Callable
from pathlib import Path

from sqlalchemy import delete, select
from sqlalchemy.orm import Session

from app.datos.modelos import FragmentoIndexado, ImagenProducto, Negocio, Politica, Producto
from app.recuperacion.base import CodificadorTexto, TipoFragmento
from app.vision.base import CodificadorImagen

ETIQUETAS_POLITICA = {
    "envio": "Envíos",
    "horario": "Horario de atención",
    "pago": "Medios de pago",
    "cambios": "Cambios y devoluciones",
    "otro": "Otra información",
}


def _unicos(valores) -> list[str]:
    return list(dict.fromkeys(v.strip() for v in valores if v and v.strip()))


def texto_producto(producto: Producto) -> str:
    """Texto descriptivo del producto. No incluye precio ni stock: cambian y se leen de la
    base al responder."""
    partes = [producto.nombre.strip()]
    if producto.categoria:
        partes.append(f"Categoría: {producto.categoria}")
    if producto.descripcion:
        partes.append(producto.descripcion.strip())
    if producto.atributos:
        partes.append("; ".join(f"{k}: {v}" for k, v in producto.atributos.items() if v))
    colores = _unicos(v.color for v in producto.variantes)
    tallas = _unicos(v.talla for v in producto.variantes)
    if colores:
        partes.append("Colores: " + ", ".join(colores))
    if tallas:
        partes.append("Tallas: " + ", ".join(tallas))
    return ". ".join(partes)


def texto_politica(politica: Politica) -> str:
    return f"{ETIQUETAS_POLITICA.get(politica.tipo, politica.tipo)}: {politica.texto.strip()}"


class Indexador:
    """Índice de texto (productos y políticas) y, si hay codificador de imagen, de las fotos
    del catálogo (para buscar por la foto que envía el cliente)."""

    def __init__(
        self, codificador: CodificadorTexto, codificador_imagen: CodificadorImagen | None = None
    ) -> None:
        self.codificador = codificador
        self.codificador_imagen = codificador_imagen

    @staticmethod
    def _guardar(
        sesion: Session,
        negocio_id: int,
        tipo: TipoFragmento,
        ref_id: int,
        modelo: str,
        texto: str,
        vectorizar: Callable[[], list[float]],
    ) -> None:
        fila = sesion.scalar(
            select(FragmentoIndexado).where(
                FragmentoIndexado.tipo == tipo,
                FragmentoIndexado.ref_id == ref_id,
                FragmentoIndexado.modelo == modelo,
            )
        )
        if fila is not None and fila.texto == texto:
            return  # sin cambios: no se vuelve a codificar
        vector = vectorizar()
        if fila is None:
            sesion.add(
                FragmentoIndexado(
                    negocio_id=negocio_id,
                    tipo=tipo,
                    ref_id=ref_id,
                    modelo=modelo,
                    texto=texto,
                    vector=vector,
                )
            )
        else:
            fila.texto, fila.vector = texto, vector

    def _guardar_texto(
        self, sesion: Session, negocio_id: int, tipo: TipoFragmento, ref_id: int, texto: str
    ) -> None:
        self._guardar(
            sesion, negocio_id, tipo, ref_id, self.codificador.nombre, texto,
            lambda: self.codificador.codificar_pasajes([texto])[0],
        )  # fmt: skip

    def indexar_producto(self, sesion: Session, producto: Producto) -> None:
        self._guardar_texto(
            sesion, producto.negocio_id, "producto", producto.id, texto_producto(producto)
        )

    def indexar_politica(self, sesion: Session, politica: Politica) -> None:
        self._guardar_texto(
            sesion, politica.negocio_id, "politica", politica.id, texto_politica(politica)
        )

    def indexar_imagen(
        self, sesion: Session, negocio_id: int, imagen: ImagenProducto, contenido: bytes
    ) -> None:
        """Embedding CLIP de una foto del catálogo. `texto` guarda la ruta del archivo."""
        if self.codificador_imagen is None:
            return
        self._guardar(
            sesion, negocio_id, "imagen", imagen.id, self.codificador_imagen.nombre, imagen.ruta,
            lambda: self.codificador_imagen.codificar([contenido])[0],
        )  # fmt: skip

    @staticmethod
    def eliminar(sesion: Session, tipo: TipoFragmento, ref_id: int) -> None:
        """Quita el fragmento de todos los modelos (al borrar el producto, la foto o la
        política)."""
        sesion.execute(
            delete(FragmentoIndexado).where(
                FragmentoIndexado.tipo == tipo, FragmentoIndexado.ref_id == ref_id
            )
        )

    def reindexar_negocio(
        self, sesion: Session, negocio: Negocio, dir_medios: Path | None = None
    ) -> None:
        for producto in negocio.productos:
            self.indexar_producto(sesion, producto)
            if dir_medios is not None:
                for imagen in producto.imagenes:
                    archivo = Path(dir_medios) / imagen.ruta
                    if archivo.exists():
                        self.indexar_imagen(sesion, negocio.id, imagen, archivo.read_bytes())
        for politica in negocio.politicas:
            self.indexar_politica(sesion, politica)
