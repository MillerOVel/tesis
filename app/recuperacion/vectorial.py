"""Recuperación por similitud coseno sobre los embeddings del catálogo.

Búsqueda exacta (sin índice aproximado): los catálogos de un microemprendimiento tienen decenas
o cientos de productos, y la búsqueda exacta es determinista, lo que ayuda a la
reproducibilidad de las corridas de evaluación.
"""

from pgvector.sqlalchemy import Vector
from sqlalchemy import Float, bindparam, select
from sqlalchemy.orm import Session

from app.datos.modelos import FragmentoIndexado
from app.recuperacion.base import CodificadorTexto, Recuperado, TipoFragmento


class RecuperadorVectorial:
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
        consulta_vec = self.codificador.codificar_consultas([consulta])[0]
        filtro = (
            FragmentoIndexado.negocio_id == negocio_id,
            FragmentoIndexado.tipo == tipo,
            FragmentoIndexado.modelo == self.nombre_modelo,
        )
        if sesion.get_bind().dialect.name == "postgresql":
            distancia = FragmentoIndexado.vector.op("<=>", return_type=Float)(
                bindparam("consulta", consulta_vec, type_=Vector())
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
                (
                    (ref_id, sum(a * b for a, b in zip(v, consulta_vec, strict=True)))
                    for ref_id, v in filas
                ),
                key=lambda c: (-c[1], c[0]),
            )[:top_k]
        return [Recuperado(tipo, ref_id, p) for ref_id, p in candidatos if p >= umbral]
