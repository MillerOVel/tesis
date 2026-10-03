"""Indexa todos los negocios con el modelo de embeddings configurado.

Útil al cambiar `modelo_embeddings_texto` o `modelo_embeddings_imagen` (p. ej., para
comparar E5 base y small):
`uv run python -m scripts.reindexar`. Los índices de otros modelos se conservan.
"""

from sqlalchemy import select

from app.datos.modelos import Negocio
from scripts.comun import dir_medios, servicios


def main() -> None:
    sesiones, _, indexador = servicios()
    with sesiones() as sesion:
        negocios = sesion.scalars(select(Negocio)).all()
        for negocio in negocios:
            indexador.reindexar_negocio(sesion, negocio, dir_medios())
        sesion.commit()
    imagen = indexador.codificador_imagen.nombre if indexador.codificador_imagen else "—"
    print(
        f"{len(negocios)} negocio(s) indexados con {indexador.codificador.nombre} (texto) "
        f"y {imagen} (fotos)."
    )


if __name__ == "__main__":
    main()
