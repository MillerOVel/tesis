"""Arma las instrucciones del modelo con los datos vigentes del negocio (aumento del RAG)."""

from decimal import Decimal
from string import Template

from app.datos.modelos import Negocio, Politica, Producto
from app.recuperacion.indexador import texto_politica

SIN_PRODUCTOS = "(Ningún producto del catálogo coincide con la consulta.)"
SIN_POLITICAS = "(El negocio no registró políticas.)"


def soles(monto: Decimal) -> str:
    return f"S/ {monto:.2f}"


def ficha_producto(producto: Producto) -> str:
    """Ficha con precio y stock leídos de la base en el momento de responder."""
    lineas = [f"[P{producto.id}] {producto.nombre} — Precio: {soles(producto.precio)}"]
    if producto.categoria:
        lineas.append(f"  Categoría: {producto.categoria}")
    if producto.descripcion:
        lineas.append(f"  Descripción: {producto.descripcion.strip()}")
    if producto.atributos:
        attrs = "; ".join(f"{k}: {v}" for k, v in producto.atributos.items() if v)
        lineas.append(f"  Atributos: {attrs}")
    if producto.variantes:
        lineas.append("  Variantes:")
        for v in producto.variantes:
            nombre = ", ".join(
                x
                for x in (
                    f"talla {v.talla}" if v.talla else "",
                    f"color {v.color}" if v.color else "",
                )
                if x
            )
            existencias = f"{v.stock} en stock" if v.stock > 0 else "agotado"
            precio = f" ({soles(v.precio)})" if v.precio is not None else ""
            lineas.append(f"    - {nombre or 'única'}: {existencias}{precio}")
    else:
        lineas.append("  Variantes: no registradas (consultar existencias con el negocio)")
    return "\n".join(lineas)


def construir_instrucciones(
    plantilla: str,
    negocio: Negocio,
    productos: list[Producto],
    politicas: list[Politica],
    tono_por_defecto: str,
) -> str:
    return Template(plantilla).safe_substitute(
        negocio=negocio.nombre,
        tono=negocio.tono.strip() or tono_por_defecto,
        productos="\n".join(ficha_producto(p) for p in productos) or SIN_PRODUCTOS,
        politicas="\n".join(f"- {texto_politica(p)}" for p in politicas) or SIN_POLITICAS,
    )
