"""Catálogo público del negocio: lo que ve el cliente en el catálogo web (/catalogo/{slug}) y en
las fotos que el agente adjunta a sus respuestas."""

from dataclasses import dataclass

from app.datos.modelos import Producto


@dataclass(frozen=True)
class ProductoMostrado:
    """Producto cuya foto acompaña una respuesta del agente."""

    id: int
    nombre: str
    precio: str
    foto: str  # ruta pública de la primera foto (/medios/…)
    enlace: str  # ficha del producto en el catálogo web


def enlace_catalogo(url_publica: str | None, slug: str, producto_id: int | None = None) -> str:
    """Enlace al catálogo web; absoluto si se conoce la URL pública (Telegram lo necesita)."""
    base = (url_publica or "").rstrip("/")
    ancla = f"#p{producto_id}" if producto_id is not None else ""
    return f"{base}/catalogo/{slug}{ancla}"


def enlace_pedido(url_publica: str | None, slug: str, origen: str, **ref: int | str) -> str:
    """Enlace al WhatsApp del negocio que pasa por /ir/whatsapp para registrar el clic.

    `ref`: producto=<id> o aviso=<código>. El texto del mensaje lo arma el servidor."""
    base = (url_publica or "").rstrip("/")
    consulta = "&".join(f"{k}={v}" for k, v in (("origen", origen), *ref.items()))
    return f"{base}/ir/whatsapp/{slug}?{consulta}"


def texto_precio(producto: Producto) -> str:
    """Precio para el cliente: «S/ 39.90», o «desde S/ 35.00» si alguna variante con
    existencias cuesta menos que el precio base."""
    precios = {v.precio_efectivo for v in producto.variantes if v.stock > 0}
    minimo = min(precios, default=producto.precio)
    prefijo = "desde " if len(precios | {producto.precio}) > 1 and minimo < producto.precio else ""
    return f"{prefijo}S/ {minimo:.2f}"


def disponibles(producto: Producto, campo: str) -> list[tuple[str, bool]]:
    """Tallas o colores del producto, en el orden registrado, y si quedan existencias."""
    valores: dict[str, bool] = {}
    for v in producto.variantes:
        valor = getattr(v, campo).strip()
        if valor:
            valores[valor] = valores.get(valor, False) or v.stock > 0
    return list(valores.items())


def agotado(producto: Producto) -> bool:
    return bool(producto.variantes) and all(v.stock <= 0 for v in producto.variantes)


def mostrado(producto: Producto, url_publica: str | None) -> ProductoMostrado:
    return ProductoMostrado(
        id=producto.id,
        nombre=producto.nombre,
        precio=texto_precio(producto),
        foto=f"/medios/{producto.imagenes[0].ruta}",
        enlace=enlace_catalogo(url_publica, producto.negocio.slug, producto.id),
    )


def por_categoria(productos: list[Producto]) -> list[tuple[str, list[Producto]]]:
    """Productos agrupados por categoría (alfabética; «Otros» al final); en cada una, primero
    los que tienen existencias."""
    grupos: dict[str, list[Producto]] = {}
    for p in productos:
        grupos.setdefault((p.categoria or "").strip().lower(), []).append(p)
    orden = sorted(grupos, key=lambda c: (c == "", c))
    return [
        (c or "otros", sorted(grupos[c], key=lambda p: (agotado(p), p.nombre.lower())))
        for c in orden
    ]
