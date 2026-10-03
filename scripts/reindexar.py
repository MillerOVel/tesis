"""Indexa todos los negocios con el modelo de embeddings configurado.

Útil al cambiar `modelo_embeddings_texto` (p. ej., para comparar E5 base y small):
`uv run python -m scripts.reindexar`. Los índices de otros modelos se conservan.
"""

from sqlalchemy import select

from app.datos.modelos import Negocio
from scripts.comun import servicios


def main() -> None:
    sesiones, _, indexador = servicios()
    with sesiones() as sesion:
        negocios = sesion.scalars(select(Negocio)).all()
        for negocio in negocios:
            indexador.reindexar_negocio(sesion, negocio)
        sesion.commit()
    print(f"{len(negocios)} negocio(s) indexados con {indexador.codificador.nombre}.")


if __name__ == "__main__":
    main()
