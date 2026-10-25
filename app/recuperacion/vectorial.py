"""Recuperación por similitud coseno sobre los embeddings del catálogo.

Búsqueda exacta (sin índice aproximado): los catálogos de un microemprendimiento tienen decenas
o cientos de productos, y la búsqueda exacta es determinista, lo que ayuda a la
reproducibilidad de las corridas de evaluación.
"""

from pgvector.sqlalchemy import Vector
from sqlalchemy import Float, bindparam, select
from sqlalchemy.orm import Session

from app.datos.modelos import FragmentoIndexado, ImagenProducto
from app.recuperacion.base import CodificadorTexto, Recuperado, TipoFragmento


def buscar(
    sesion: Session,
    negocio_id: int,
    vector: list[float],
    tipo: TipoFragmento,
    modelo: str,
    top_k: int,
    umbral: float,
) -> list[tuple[int, float]]:
    """(ref_id, similitud) de los `top_k` fragmentos más parecidos, de mayor a menor."""
    filtro = (
        FragmentoIndexado.negocio_id == negocio_id,
        FragmentoIndexado.tipo == tipo,
        FragmentoIndexado.modelo == modelo,
    )
    if sesion.get_bind().dialect.name == "postgresql":
        distancia = FragmentoIndexado.vector.op("<=>", return_type=Float)(
            bindparam("consulta", vector, type_=Vector())
        )
        filas = sesion.execute(
            select(FragmentoIndexado.ref_id, (1 - distancia).label("puntaje"))
            .where(*filtro)
            .order_by(distancia, FragmentoIndexado.ref_id)
            .limit(top_k)
        ).all()
        candidatos = [(ref_id, float(p)) for ref_id, p in filas]
    else:
        filas = sesion.execute(
            select(FragmentoIndexado.ref_id, FragmentoIndexado.vector).where(*filtro)
        ).all()
        # Los vectores están normalizados: el producto punto es la similitud coseno.
        candidatos = sorted(
            ((ref_id, sum(a * b for a, b in zip(v, vector, strict=True))) for ref_id, v in filas),
            key=lambda c: (-c[1], c[0]),
        )[:top_k]
    return [(ref_id, p) for ref_id, p in candidatos if p >= umbral]


class RecuperadorVectorial:
    """Recuperación de texto (productos o políticas) con el codificador de texto."""

    def __init__(self, codificador: CodificadorTexto) -> None:
        self.codificador = codificador
        self.nombre_modelo = codificador.nombre

    def recuperar(
        self,
        sesion: Session,
        negocio_id: int,
        consulta: str,
        tipo: TipoFragmento,
        top_k: int,
        umbral: float,
    ) -> list[Recuperado]:
        vector = self.codificador.codificar_consultas([consulta])[0]
        return [
            Recuperado(tipo, ref_id, p)
            for ref_id, p in buscar(
                sesion, negocio_id, vector, tipo, self.nombre_modelo, top_k, umbral
            )
        ]

    def recuperar_por_imagen(
        self,
        sesion: Session,
        negocio_id: int,
        vector: list[float],
        modelo: str,
        top_k: int,
        umbral: float,
    ) -> list[Recuperado]:
        return productos_por_imagen(sesion, negocio_id, vector, modelo, top_k, umbral)


def productos_por_imagen(
    sesion: Session,
    negocio_id: int,
    vector: list[float],
    modelo: str,
    top_k: int,
    umbral: float,
) -> list[Recuperado]:
    """Productos cuyas fotos se parecen más a la imagen (embedding CLIP). Un producto con
    varias fotos cuenta una sola vez, con su foto más parecida."""
    # Se piden más fotos que productos porque un producto puede tener varias.
    fotos = buscar(sesion, negocio_id, vector, "imagen", modelo, top_k * 3, umbral)
    producto_de = dict(
        sesion.execute(
            select(ImagenProducto.id, ImagenProducto.producto_id).where(
                ImagenProducto.id.in_([i for i, _ in fotos])
            )
        ).all()
    )
    resultado: dict[int, float] = {}
    for imagen_id, puntaje in fotos:
        producto_id = producto_de.get(imagen_id)
        if producto_id is not None and producto_id not in resultado:
            resultado[producto_id] = puntaje
    return [Recuperado("producto", pid, p) for pid, p in list(resultado.items())[:top_k]]
