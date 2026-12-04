"""Convierte las hojas 3_Catalogo y 3b_Politicas de la plantilla de campo al YAML que carga el PMV.

Uso (openpyxl no es dependencia del PMV, se agrega solo para esta conversión):

    uv run --with openpyxl python -m scripts.plantilla_a_yaml \
        datos_locales/plantilla_datos_campo.xlsx datos_locales/catalogos \
        --corpus datos_locales/corpus/consultas_imagen.csv

Escribe `<salida>/N1/catalogo.yaml`, … (uno por negocio con productos) y avisa si falta alguna
foto o si el corpus nombra productos que no están en el catálogo (el arnés compara por nombre).
Luego cada catálogo se carga con:

    uv run python -m scripts.cargar_demo datos_locales/catalogos/N1/catalogo.yaml \
        --fotos datos_locales/catalogos/N1/fotos
"""

import argparse
import csv
from collections import defaultdict
from pathlib import Path

import yaml

from app.catalogo.carga import fotos_de
from app.evaluacion.corpus import SEPARADOR_PRODUCTOS, normalizar

# Fila de encabezados en las hojas de la plantilla (las tres primeras son título e instrucciones).
FILA_ENCABEZADOS = 3
NEGOCIO_EJEMPLO = "n0"
# Columna de 3b_Politicas → tipo de política del PMV.
POLITICAS = {"envio": "envio", "horario": "horario", "pago": "pago", "cambios": "cambios",
             "otras": "otro"}  # fmt: skip


def _texto(valor) -> str:
    return "" if valor is None else str(valor).strip()


def _numero(valor) -> int | float:
    numero = float(str(valor).replace(",", "."))
    return int(numero) if numero.is_integer() else numero


def registros(filas: list[tuple]) -> list[dict]:
    """Filas de una hoja → diccionarios con los encabezados, sin la fila de ejemplo ni vacías."""
    encabezados = [_texto(c) for c in filas[FILA_ENCABEZADOS]]
    salida = []
    for fila in filas[FILA_ENCABEZADOS + 1 :]:
        registro = {k: v for k, v in zip(encabezados, fila, strict=False) if k}
        negocio = _texto(registro.get("negocio")).lower()
        if negocio and negocio != NEGOCIO_EJEMPLO:
            registro["negocio"] = negocio
            salida.append(registro)
    return salida


def atributos(texto: str) -> dict[str, str]:
    """«material: lino; manga: corta» → {"material": "lino", "manga": "corta"}."""
    pares = (parte.split(":", 1) for parte in texto.split(";") if ":" in parte)
    return {k.strip(): v.strip() for k, v in pares if k.strip() and v.strip()}


def catalogos(filas_catalogo: list[dict], filas_politicas: list[dict]) -> dict[str, dict]:
    """Agrupa las variantes por negocio y producto (clave) y arma el YAML de cada negocio."""
    politicas = {p["negocio"]: p for p in filas_politicas}
    productos: dict[str, dict[str, dict]] = defaultdict(dict)
    for fila in filas_catalogo:
        clave = _texto(fila.get("clave"))
        if not clave:
            continue
        producto = productos[fila["negocio"]].setdefault(clave, {
            "nombre": _texto(fila["nombre"]),
            "clave": clave,
            "categoria": _texto(fila.get("categoria")),
            "precio": _numero(fila["precio"]),
            "descripcion": _texto(fila.get("descripcion")),
            "atributos": atributos(_texto(fila.get("atributos"))),
            "variantes": [],
        })  # fmt: skip
        if _texto(fila.get("talla")) or _texto(fila.get("color")):
            variante = [_texto(fila.get("talla")), _texto(fila.get("color")),
                        int(_numero(fila.get("stock") or 0))]  # fmt: skip
            if _texto(fila.get("precio_variante")):
                variante.append(_numero(fila["precio_variante"]))
            producto["variantes"].append(variante)
    salida = {}
    for negocio, por_clave in productos.items():
        politica = politicas.get(negocio, {})
        salida[negocio] = {
            "negocio": {
                "nombre": _texto(politica.get("nombre_ficticio")) or f"Tienda {negocio.upper()}",
                "slug": negocio,
                "tono": _texto(politica.get("tono")),
            },
            "politicas": {
                tipo: _texto(politica.get(columna))
                for columna, tipo in POLITICAS.items()
                if _texto(politica.get(columna))
            },
            "productos": list(por_clave.values()),
        }
    return salida


def productos_fuera_del_catalogo(ruta_corpus: Path, catalogo: dict[str, dict]) -> dict[str, set]:
    """Productos esperados del corpus que no coinciden con ningún nombre del catálogo."""
    nombres = {n: {normalizar(p["nombre"]) for p in c["productos"]} for n, c in catalogo.items()}
    faltan: dict[str, set] = defaultdict(set)
    with open(ruta_corpus, encoding="utf-8-sig", newline="") as f:
        for fila in csv.DictReader(f):
            negocio = fila["negocio"].strip().lower()
            esperados = fila["productos_esperados"].split(SEPARADOR_PRODUCTOS)
            for producto in filter(None, map(str.strip, esperados)):
                if normalizar(producto) not in nombres.get(negocio, set()):
                    faltan[negocio].add(producto)
    return dict(faltan)


def _leer_hoja(libro, nombre: str) -> list[tuple]:
    return list(libro[nombre].iter_rows(values_only=True))


def main() -> None:
    import openpyxl

    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawTextHelpFormatter
    )
    parser.add_argument("plantilla", type=Path)
    parser.add_argument(
        "salida", type=Path, help="Carpeta con una subcarpeta por negocio (N1, N2…)"
    )
    parser.add_argument(
        "--corpus", type=Path, action="append", default=[],
        help="CSV del corpus para verificar los nombres de productos (repetible)",
    )  # fmt: skip
    args = parser.parse_args()

    libro = openpyxl.load_workbook(args.plantilla, read_only=True, data_only=True)
    resultado = catalogos(
        registros(_leer_hoja(libro, "3_Catalogo")), registros(_leer_hoja(libro, "3b_Politicas"))
    )
    avisos = 0
    for negocio, datos in sorted(resultado.items()):
        carpeta = args.salida / negocio.upper()
        carpeta.mkdir(parents=True, exist_ok=True)
        ruta = carpeta / "catalogo.yaml"
        with open(ruta, "w", encoding="utf-8", newline="\n") as f:
            f.write("# Generado por scripts/plantilla_a_yaml.py desde la plantilla de campo.\n")
            f.write("# No editar a mano: corregir la plantilla y volver a convertir.\n")
            yaml.safe_dump(datos, f, allow_unicode=True, sort_keys=False, width=100)
        n_variantes = sum(len(p["variantes"]) for p in datos["productos"])
        n_fotos = sum(len(fotos_de(carpeta / "fotos", p["clave"])) for p in datos["productos"])
        print(f"{ruta}: {len(datos['productos'])} productos, {n_variantes} variantes, "
              f"{len(datos['politicas'])} políticas, {n_fotos} fotos")  # fmt: skip
        for p in datos["productos"]:
            if not fotos_de(carpeta / "fotos", p["clave"]):
                print(f"  AVISO: «{p['nombre']}» no tiene fotos ({p['clave']}_1.jpg)")
                avisos += 1
    for ruta_corpus in args.corpus:
        for negocio, faltan in sorted(productos_fuera_del_catalogo(ruta_corpus, resultado).items()):
            for producto in sorted(faltan):
                print(f"  AVISO: {ruta_corpus.name} ({negocio}) nombra «{producto}», "
                      "que no está en el catálogo")  # fmt: skip
                avisos += 1
    print(f"{avisos} avisos." if avisos else "Sin avisos.")


if __name__ == "__main__":
    main()
