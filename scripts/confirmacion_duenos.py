"""Genera un Excel por negocio para que su dueño confirme las respuestas de referencia del corpus.

Uso (openpyxl y pillow solo se agregan para esta tarea):

    uv run --with openpyxl --with pillow python -m scripts.confirmacion_duenos \
        datos_locales/corpus/corpus_particionado.csv datos_locales/catalogos \
        datos_locales/confirmacion

Cada archivo `confirmacion_N1.xlsx` tiene tres hojas: instrucciones, las consultas del negocio
(con la foto del cliente cuando la hay) y el catálogo con el que se escribieron las respuestas.
No muestra la partición (desarrollo/evaluación): el dueño confirma todas por igual.

Con `--muestra 20` genera en cambio `muestra_N1.xlsx`, … con 20 consultas por negocio elegidas al
azar (semilla fija), estratificadas por estrato (con foto o texto; producto en el catálogo o fuera
de él) en proporción a su tamaño. El investigador las lee al dueño y anota su respuesta; la hoja
«Conformidad general» registra la aceptación del conjunto y dónde está la evidencia.
"""

import argparse
import csv
import random
import shutil
from collections import defaultdict
from pathlib import Path

import yaml

ALTO_FOTO, ANCHO_FOTO = 110, 160  # píxeles de la miniatura (cabe en la columna D)
COLUMNAS = [  # (encabezado, ancho)
    ("id", 10), ("tipo", 15), ("Mensaje del cliente", 42), ("Foto del cliente", 24),
    ("Respuesta propuesta", 60), ("Productos que debe mencionar", 30),
    ("¿Es correcta? (Sí / No)", 14), ("Si no: escriba la respuesta correcta", 50),
    ("Comentario", 30),
]  # fmt: skip
TIPOS = {"disponibilidad": "Disponibilidad", "caracteristicas": "Características",
         "precio": "Precio", "recomendacion": "Recomendación", "imagen": "Con foto"}  # fmt: skip
INSTRUCCIONES = [
    "Confirmación de las respuestas de referencia · Tesis PMV (UNI-FIIS)",
    "",
    "Cada fila es una consulta real de un cliente de su negocio (sin nombres ni teléfonos).",
    "La columna «Respuesta propuesta» es lo que su tienda debería contestar según el catálogo de",
    "la hoja «Catálogo usado» (precios, tallas, colores, stock y políticas a la fecha de corte).",
    "",
    "Qué hacer en cada fila:",
    "  1. Lea el mensaje del cliente (y la foto, si la hay) y la respuesta propuesta.",
    "  2. En «¿Es correcta?» elija Sí si usted respondería eso (aunque con otras palabras).",
    "  3. Si elige No, escriba en la columna siguiente la respuesta correcta.",
    "  4. Use «Comentario» para cualquier observación (por ejemplo, un producto mal identificado).",
    "",
    "Importante:",
    "  • Juzgue con el catálogo de la hoja «Catálogo usado», no con el stock de hoy.",
    "  • Lo que va entre corchetes, como [Publicación: Shorts falda], es la publicación de",
    "    Marketplace desde la que escribió el cliente.",
    "  • Las filas marcadas como «producto fuera del catálogo» preguntan por algo que no está en",
    "    ese catálogo: la respuesta correcta es decir que no se tiene (no ofrecerlo).",
    "  • No hace falta corregir la redacción: solo si el dato o el sentido están mal.",
]


CONFORMIDAD = [
    ("Negocio", ""),
    ("Fecha de la conformidad general", ""),
    ("Medio (llamada, audio, mensaje de WhatsApp, en persona)", ""),
    ("Qué aceptó el dueño (resumen o texto literal)", ""),
    ("Archivo de evidencia en datos_locales/firmas/", ""),
    ("Fecha de la revisión de la muestra", ""),
    ("Medio de la revisión de la muestra", ""),
]


def _estrato(fila: dict) -> tuple[str, str]:
    foto = "foto" if fila["tipo_consulta"] == "imagen" else "texto"
    return foto, "catalogo" if fila["productos_esperados"].strip() else "fuera"


def muestra(filas: list[dict], n: int, semilla: str) -> list[dict]:
    """n filas al azar, con asignación proporcional por estrato (mayor resto) y semilla fija."""
    if n >= len(filas):
        return sorted(filas, key=lambda f: f["id"])
    estratos = defaultdict(list)
    for fila in sorted(filas, key=lambda f: f["id"]):
        estratos[_estrato(fila)].append(fila)
    cuotas = {e: n * len(g) / len(filas) for e, g in estratos.items()}
    asignado = {e: int(c) for e, c in cuotas.items()}
    restos = sorted(cuotas, key=lambda e: (cuotas[e] - asignado[e], e), reverse=True)
    for e in restos[: n - sum(asignado.values())]:
        asignado[e] += 1
    azar = random.Random(semilla)
    elegidas = [f for e in sorted(estratos) for f in azar.sample(estratos[e], asignado[e])]
    return sorted(elegidas, key=lambda f: f["id"])


def _consultas(ruta: Path) -> dict[str, list[dict]]:
    por_negocio = defaultdict(list)
    with open(ruta, encoding="utf-8-sig", newline="") as f:
        for fila in csv.DictReader(f):
            por_negocio[fila["negocio"].strip().lower()].append(fila)
    return por_negocio


def _hoja_catalogo(hoja, catalogo: dict) -> None:
    from openpyxl.styles import Alignment, Font

    negrita = Font(bold=True)
    hoja.append(["Producto", "Precio (S/)", "Talla", "Color", "Unidades", "Precio de la variante"])
    for celda in hoja[1]:
        celda.font = negrita
    for p in catalogo["productos"]:
        for talla, color, stock, *precio in p.get("variantes", []) or [["", "", ""]]:
            extra = precio[0] if precio else ""
            hoja.append([p["nombre"], p["precio"], talla, color, stock, extra])
    hoja.append([])
    hoja.append(["Políticas"])
    hoja.cell(hoja.max_row, 1).font = negrita
    for tipo, texto in catalogo.get("politicas", {}).items():
        hoja.append([tipo, texto])
        hoja.cell(hoja.max_row, 2).alignment = Alignment(wrap_text=True, vertical="top")
    hoja.append(["tono", catalogo["negocio"].get("tono", "")])
    for col, ancho in zip("ABCDEF", (40, 80, 10, 14, 10, 20), strict=True):
        hoja.column_dimensions[col].width = ancho


def generar(
    filas: list[dict], catalogo: dict, dir_corpus: Path, salida: Path, es_muestra: bool = False
) -> None:
    from openpyxl import Workbook
    from openpyxl.drawing.image import Image
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.worksheet.datavalidation import DataValidation
    from PIL import Image as Pil

    libro = Workbook()
    leeme = libro.active
    leeme.title = "Instrucciones"
    for linea in INSTRUCCIONES:
        leeme.append([linea])
    leeme["A1"].font = Font(bold=True, size=13)
    leeme.column_dimensions["A"].width = 100

    if es_muestra:
        leeme.append([""])
        leeme.append(
            ["Muestra: el investigador lee cada fila al dueño y anota su respuesta en las"]
        )
        leeme.append(
            ["columnas amarillas. En «Conformidad general» registre la aceptación del conjunto."]
        )
        conformidad = libro.create_sheet("Conformidad general")
        for etiqueta, valor in CONFORMIDAD:
            conformidad.append([etiqueta, valor])
            conformidad.cell(conformidad.max_row, 1).font = Font(bold=True)
            conformidad.cell(conformidad.max_row, 2).fill = PatternFill("solid", fgColor="FFF2CC")
        conformidad["B1"] = salida.stem.split("_")[-1]
        conformidad.column_dimensions["A"].width = 55
        conformidad.column_dimensions["B"].width = 70

    hoja = libro.create_sheet("Consultas", 1)
    hoja.append([c for c, _ in COLUMNAS])
    for i, (_, ancho) in enumerate(COLUMNAS, start=1):
        hoja.column_dimensions[hoja.cell(1, i).column_letter].width = ancho
        hoja.cell(1, i).font = Font(bold=True, color="FFFFFF")
        hoja.cell(1, i).fill = PatternFill("solid", fgColor="1F4E78")
        hoja.cell(1, i).alignment = Alignment(wrap_text=True, vertical="center")
    hoja.freeze_panes = "C2"
    hoja.page_setup.orientation = "landscape"
    hoja.page_setup.paperSize = hoja.PAPERSIZE_A4
    hoja.page_setup.fitToWidth, hoja.page_setup.fitToHeight = 1, 0
    hoja.sheet_properties.pageSetUpPr.fitToPage = True
    hoja.print_title_rows = "1:1"
    amarillo = PatternFill("solid", fgColor="FFF2CC")
    validacion = DataValidation(type="list", formula1='"Sí,No"', allow_blank=True)
    hoja.add_data_validation(validacion)
    miniaturas = salida.parent / f".miniaturas_{salida.stem}"

    for fila in sorted(filas, key=lambda f: f["id"]):
        fuera = not fila["productos_esperados"].strip()
        hoja.append([
            fila["id"], TIPOS.get(fila["tipo_consulta"], fila["tipo_consulta"]),
            fila["texto"] or "(solo envió la foto)", "",
            fila["respuesta_referencia"],
            fila["productos_esperados"].replace(";", "\n") or "— producto fuera del catálogo —",
            "", "", "",
        ])  # fmt: skip
        r = hoja.max_row
        for c in range(1, len(COLUMNAS) + 1):
            hoja.cell(r, c).alignment = Alignment(wrap_text=True, vertical="top")
        for c in (7, 8, 9):
            hoja.cell(r, c).fill = amarillo
        validacion.add(hoja.cell(r, 7))
        if fuera:
            hoja.cell(r, 6).font = Font(italic=True, color="9C0006")
        hoja.row_dimensions[r].height = 75
        if fila["ruta_imagen"]:
            miniaturas.mkdir(parents=True, exist_ok=True)
            original = Pil.open(dir_corpus / fila["ruta_imagen"]).convert("RGB")
            original.thumbnail((ANCHO_FOTO, ALTO_FOTO))
            ruta_mini = miniaturas / f"{fila['id']}.png"
            original.save(ruta_mini)
            hoja.add_image(Image(str(ruta_mini)), f"D{r}")
            hoja.row_dimensions[r].height = max(75, original.height * 0.75 + 6)

    _hoja_catalogo(libro.create_sheet("Catálogo usado"), catalogo)
    libro.save(salida)
    shutil.rmtree(miniaturas, ignore_errors=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("corpus", type=Path)
    parser.add_argument("catalogos", type=Path, help="Carpeta con N1/catalogo.yaml, N2/…")
    parser.add_argument("salida", type=Path)
    parser.add_argument("--muestra", type=int, help="consultas por negocio (muestra estratificada)")
    parser.add_argument("--semilla", default="20261204", help="semilla de la muestra")
    args = parser.parse_args()
    args.salida.mkdir(parents=True, exist_ok=True)
    for negocio, filas in sorted(_consultas(args.corpus).items()):
        ruta_catalogo = args.catalogos / negocio.upper() / "catalogo.yaml"
        catalogo = yaml.safe_load(ruta_catalogo.read_text(encoding="utf-8"))
        if args.muestra:
            filas = muestra(filas, args.muestra, f"{args.semilla}-{negocio}")
            destino = args.salida / f"muestra_{negocio.upper()}.xlsx"
        else:
            destino = args.salida / f"confirmacion_{negocio.upper()}.xlsx"
        generar(filas, catalogo, args.corpus.parent, destino, es_muestra=bool(args.muestra))
        con_foto = sum(1 for f in filas if f["ruta_imagen"])
        print(f"{destino}: {len(filas)} consultas ({con_foto} con foto)")


if __name__ == "__main__":
    main()
