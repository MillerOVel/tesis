"""Carga el catálogo ficticio de demostración: `uv run python -m scripts.cargar_demo`."""

import argparse
import os
from pathlib import Path

from sqlalchemy import select

from app.catalogo.carga import cargar_catalogo
from app.cuentas import servicio as cuentas
from app.datos.modelos import Usuario
from scripts.comun import servicios

RAIZ = Path(__file__).resolve().parent.parent


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archivo", nargs="?", default=RAIZ / "datos_demo" / "tienda_ropa.yaml")
    parser.add_argument("--fotos", default=RAIZ / "datos_demo" / "fotos", type=Path)
    args = parser.parse_args()
    sesiones, catalogo, indexador = servicios()
    with sesiones() as sesion:
        negocio = cargar_catalogo(sesion, catalogo, Path(args.archivo), args.fotos)
        cuenta = sesion.scalar(select(Usuario).where(Usuario.negocio_id == negocio.id))
        # La clave del dueño de demostración se lee del entorno, nunca del repositorio.
        clave = os.environ.get("VENDE_DEMO_CLAVE", "")
        if cuenta is None and clave:
            cuenta = cuentas.crear_usuario(sesion, negocio, negocio.slug, clave)
        sesion.commit()
        fotos = sum(len(p.imagenes) for p in negocio.productos)
        imagen = indexador.codificador_imagen.nombre if indexador.codificador_imagen else "—"
        print(
            f"Negocio «{negocio.nombre}»: {len(negocio.productos)} productos y "
            f"{len(negocio.politicas)} políticas indexados con {indexador.codificador.nombre}; "
            f"{fotos} fotos indexadas con {imagen}.\n"
            f"Panel: /panel/{negocio.slug}  ·  Chat: /chat/{negocio.slug}"
        )
        if cuenta is None:
            print("Sin cuenta del panel: define VENDE_DEMO_CLAVE en .env y vuelve a ejecutar.")
        else:
            print(f"Usuario del panel: {cuenta.usuario} (clave en VENDE_DEMO_CLAVE)")


if __name__ == "__main__":
    main()
