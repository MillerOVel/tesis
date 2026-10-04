"""Arma las instrucciones del modelo con los datos vigentes del negocio (aumento del RAG)."""

from decimal import Decimal
from string import Template

from app.datos.modelos import Negocio, Politica, Producto
from app.recuperacion.indexador import texto_politica
from app.vision.base import DescripcionImagen

SIN_PRODUCTOS = "(Ningún producto del catálogo coincide con la consulta.)"
SIN_POLITICAS = "(El negocio no registró políticas.)"
SIN_FOTO = "(El cliente no envió fotos.)"
FOTO_NO_VISIBLE = (
    "(El cliente envió una foto, pero no puedes verla. Si no queda claro qué busca, "
    "pídele que lo describa con palabras.)"
)
FOTO_SIN_DESCRIPCION = (
    "(No tienes una descripción escrita de la foto. Los productos listados están ordenados "
    "por parecido visual con la foto según el buscador de imágenes: el primero es el más "
    "parecido. Ofrécelo como la opción más cercana, sin afirmar detalles de la foto que no "
    "puedas confirmar, como el color exacto.)"
)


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


def texto_foto(tiene_imagen: bool, vision_activa: bool, descripcion: DescripcionImagen | None):
    """Sección "Foto enviada por el cliente" de las instrucciones."""
    if not tiene_imagen:
        return SIN_FOTO
    if not vision_activa:
        return FOTO_NO_VISIBLE
    if descripcion is None:
        return FOTO_SIN_DESCRIPCION
    texto = f"Descripción automática de la foto: {descripcion.como_texto()}"
    if not descripcion.es_moda:
        texto += "\n(La foto no parece mostrar ropa, calzado ni accesorios.)"
    return texto


def construir_instrucciones(
    plantilla: str,
    negocio: Negocio,
    productos: list[Producto],
    politicas: list[Politica],
    tono_por_defecto: str,
    foto: str = SIN_FOTO,
) -> str:
    return Template(plantilla).safe_substitute(
        negocio=negocio.nombre,
        imagen=foto,
        tono=negocio.tono.strip() or tono_por_defecto,
        productos="\n".join(ficha_producto(p) for p in productos) or SIN_PRODUCTOS,
        politicas="\n".join(f"- {texto_politica(p)}" for p in politicas) or SIN_POLITICAS,
    )
