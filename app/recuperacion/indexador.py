"""Construye y mantiene el índice de recuperación del catálogo (tabla fragmento_indexado)."""

from sqlalchemy import delete, select
from sqlalchemy.orm import Session

from app.datos.modelos import FragmentoIndexado, Negocio, Politica, Producto
from app.recuperacion.base import CodificadorTexto, TipoFragmento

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
    def __init__(self, codificador: CodificadorTexto) -> None:
        self.codificador = codificador

    def _guardar(
        self, sesion: Session, negocio_id: int, tipo: TipoFragmento, ref_id: int, texto: str
    ) -> None:
        fila = sesion.scalar(
            select(FragmentoIndexado).where(
                FragmentoIndexado.tipo == tipo,
                FragmentoIndexado.ref_id == ref_id,
                FragmentoIndexado.modelo == self.codificador.nombre,
            )
        )
        if fila is not None and fila.texto == texto:
            return  # sin cambios: no se vuelve a codificar
        vector = self.codificador.codificar_pasajes([texto])[0]
        if fila is None:
            sesion.add(
                FragmentoIndexado(
                    negocio_id=negocio_id,
                    tipo=tipo,
                    ref_id=ref_id,
                    modelo=self.codificador.nombre,
                    texto=texto,
                    vector=vector,
                )
            )
        else:
            fila.texto, fila.vector = texto, vector

    def indexar_producto(self, sesion: Session, producto: Producto) -> None:
        self._guardar(
            sesion, producto.negocio_id, "producto", producto.id, texto_producto(producto)
        )

    def indexar_politica(self, sesion: Session, politica: Politica) -> None:
        self._guardar(
            sesion, politica.negocio_id, "politica", politica.id, texto_politica(politica)
        )

    @staticmethod
    def eliminar(sesion: Session, tipo: TipoFragmento, ref_id: int) -> None:
        """Quita el fragmento de todos los modelos (al borrar el producto o la política)."""
        sesion.execute(
            delete(FragmentoIndexado).where(
                FragmentoIndexado.tipo == tipo, FragmentoIndexado.ref_id == ref_id
            )
        )

    def reindexar_negocio(self, sesion: Session, negocio: Negocio) -> None:
        for producto in negocio.productos:
            self.indexar_producto(sesion, producto)
        for politica in negocio.politicas:
            self.indexar_politica(sesion, politica)
