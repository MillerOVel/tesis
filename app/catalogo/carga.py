"""Carga de un catálogo desde un archivo YAML (catálogo de demostración)."""

from decimal import Decimal
from pathlib import Path

import yaml
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.catalogo.servicio import DatosProducto, DatosVariante, ServicioCatalogo
from app.datos.modelos import Negocio


def _variante(fila: list) -> DatosVariante:
    talla, color, stock, *precio = fila
    return DatosVariante(
        talla=str(talla), color=str(color), stock=int(stock),
        precio=Decimal(str(precio[0])) if precio else None,
    )  # fmt: skip


def cargar_catalogo(sesion: Session, servicio: ServicioCatalogo, ruta: Path) -> Negocio:
    """Crea el negocio del archivo o reemplaza su catálogo y políticas si ya existe."""
    datos = yaml.safe_load(Path(ruta).read_text(encoding="utf-8"))
    info = datos["negocio"]
    negocio = sesion.scalar(select(Negocio).where(Negocio.slug == info["slug"]))
    if negocio is None:
        negocio = Negocio(slug=info["slug"], nombre=info["nombre"])
        sesion.add(negocio)
        sesion.flush()
    else:
        for producto in list(negocio.productos):
            servicio.eliminar_producto(sesion, negocio, producto.id)
        sesion.flush()
    negocio.nombre = info["nombre"]
    negocio.tono = info.get("tono", "")
    for tipo, texto in datos.get("politicas", {}).items():
        servicio.guardar_politica(sesion, negocio, tipo, texto)
    for p in datos["productos"]:
        servicio.guardar_producto(
            sesion,
            negocio,
            DatosProducto(
                nombre=p["nombre"],
                precio=Decimal(str(p["precio"])),
                descripcion=p.get("descripcion", ""),
                categoria=p.get("categoria", ""),
                atributos={k: str(v) for k, v in p.get("atributos", {}).items()},
                variantes=[_variante(v) for v in p.get("variantes", [])],
            ),
        )
    sesion.flush()
    sesion.refresh(negocio)
    return negocio
