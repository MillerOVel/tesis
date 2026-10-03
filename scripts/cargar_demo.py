"""Carga el catálogo ficticio de demostración: `uv run python -m scripts.cargar_demo`."""

import argparse
from pathlib import Path

from app.catalogo.carga import cargar_catalogo
from scripts.comun import servicios

RAIZ = Path(__file__).resolve().parent.parent


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archivo", nargs="?", default=RAIZ / "datos_demo" / "tienda_ropa.yaml")
    args = parser.parse_args()
    sesiones, catalogo, indexador = servicios()
    with sesiones() as sesion:
        negocio = cargar_catalogo(sesion, catalogo, Path(args.archivo))
        sesion.commit()
        print(
            f"Negocio «{negocio.nombre}»: {len(negocio.productos)} productos y "
            f"{len(negocio.politicas)} políticas indexados con {indexador.codificador.nombre}.\n"
            f"Panel: /panel/{negocio.slug}  ·  Chat: /chat/{negocio.slug}"
        )


if __name__ == "__main__":
    main()
