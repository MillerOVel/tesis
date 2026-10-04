"""Genera el prototipo navegable (docs/prototipo/index.html) a partir de plantilla.html.

    python docs/prototipo/construir.py

Inserta los íconos y las ilustraciones del panel real (app/plantillas_comunes) y los datos de
ejemplo del catálogo, para que el prototipo use exactamente el mismo diseño que el PMV.
"""

import re
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
COMUNES = RAIZ / "app" / "plantillas_comunes"
FOTOS = "../../datos_demo/fotos"

# (nombre, categoría, precio, stock total, foto) del catálogo de ejemplo.
CATALOGO = [
    ("Polo oversize estampado", "polos", "45.00", 11, "polo-oversize_2.jpg"),
    ("Polo básico cuello redondo", "polos", "35.00", 23, "polo-basico_1.jpg"),
    ("Jean skinny tiro alto", "jeans", "89.00", 12, "jean-skinny_1.jpg"),
    ("Jean mom fit", "jeans", "95.00", 0, "jean-mom_1.jpg"),
    ("Vestido floral de verano", "vestidos", "79.00", 5, "vestido-floral_1.jpg"),
    ("Casaca de jean clásica", "casacas", "129.00", 2, "casaca-jean_1.jpg"),
]

# (producto, foto, [(variante, stock)])
STOCK = [
    ("Polo oversize estampado", "polo-oversize_2.jpg", [("M · negro", 5), ("L · negro", 2), ("M · beige", 0), ("L · beige", 4)]),
    ("Jean mom fit", "jean-mom_1.jpg", [("26 · celeste", 0), ("28 · celeste", 3)]),
]


def macro(nombre: str) -> str:
    """Cuerpo SVG de una macro de _ilustraciones.html (sin Jinja)."""
    texto = (COMUNES / "_ilustraciones.html").read_text(encoding="utf-8")
    patron = rf"{{% macro {nombre}\(.*?\) -%}}\n(.*?)\n{{%- endmacro %}}"
    cuerpo = re.search(patron, texto, re.S).group(1)
    return cuerpo.replace('{{ clase }}', "").replace("class=\"marca-agua \"", "class=\"marca-agua\"")


def iconos() -> str:
    texto = (COMUNES / "_iconos.html").read_text(encoding="utf-8")
    return re.sub(r"\{#.*?#\}\n?", "", texto, flags=re.S)


def tarjeta_producto(nombre, categoria, precio, stock, foto) -> str:
    insignia = ""
    if stock == 0:
        insignia = '<span class="insignia insignia-peligro">Agotado</span>'
    elif stock <= 2:
        insignia = '<span class="insignia insignia-aviso">Quedan pocas</span>'
    return (
        f'<li><a class="tarjeta producto-tarjeta" href="#propuesta">'
        f'<div class="producto-foto"><img src="{FOTOS}/{foto}" alt="">{insignia}</div>'
        f'<div class="producto-datos"><span class="categoria">{categoria}</span><strong>{nombre}</strong>'
        f'<div class="pie"><span class="precio">S/ {precio}</span><span class="stock">{stock} en stock</span></div>'
        f"</div></a></li>"
    )


def grupo_stock(nombre, foto, variantes) -> str:
    filas = []
    for i, (variante, stock) in enumerate(variantes):
        estado = ""
        if stock == 0:
            estado = '<span class="insignia insignia-peligro latido">Agotado</span>'
        elif stock <= 2:
            estado = '<span class="insignia insignia-aviso">Pocas</span>'
        cambiada = " cambiada" if (nombre, i) == ("Polo oversize estampado", 1) else ""
        valor = 3 if cambiada else stock
        filas.append(
            f'<div class="stock-fila{cambiada}"><span class="variante">{variante} {estado}</span>'
            f'<div class="stepper"><button type="button"><svg class="icono icono-sm"><use href="#i-menos"/></svg></button>'
            f'<input type="number" value="{valor}"><button type="button"><svg class="icono icono-sm"><use href="#i-mas"/></svg></button></div></div>'
        )
    return (
        f'<div class="stock-grupo"><header><img src="{FOTOS}/{foto}" alt="">'
        f'<div><h3>{nombre}</h3></div></header>{"".join(filas)}</div>'
    )


def main() -> None:
    html = (AQUI / "plantilla.html").read_text(encoding="utf-8")
    html = html.replace("<!--ICONOS-->", iconos())
    html = html.replace("<!--MASCOTA-->", macro("mascota"))
    html = html.replace("<!--PAISAJE-->", macro("paisaje"))
    html = html.replace("<!--RAMITA-->", macro("ramita"))
    html = html.replace("<!--CATALOGO-->", "".join(tarjeta_producto(*p) for p in CATALOGO))
    html = html.replace("<!--STOCK-->", "".join(grupo_stock(*g) for g in STOCK))
    (AQUI / "index.html").write_text(html, encoding="utf-8")
    print(f"Prototipo generado en {AQUI / 'index.html'}")


if __name__ == "__main__":
    main()
