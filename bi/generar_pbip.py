"""Genera el proyecto de Power BI (PBIP) de la solución BI de Vende.

    python bi/generar_pbip.py

Escribe bi/powerbi/VendeBI.pbip con su modelo semántico en TMDL (VendeBI.SemanticModel) y su
reporte en PBIR (VendeBI.Report). El modelo importa las vistas del esquema `analitica`
(bi/sql/analitica.sql) por un túnel SSH; los parámetros Servidor y BaseDatos se cambian en
Power BI Desktop (Transformar datos > Editar parámetros). Los identificadores son deterministas:
volver a generar el proyecto no cambia los archivos si no cambia este script.
"""

import json
import shutil
import uuid
from pathlib import Path

DESTINO = Path(__file__).parent / "powerbi"
NOMBRE = "VendeBI"
ESPACIO = uuid.UUID("6f1c2c4e-8a4b-4a7e-9a39-2b6d9c3f0b11")
TIPOS = {
    "integer": "int64", "bigint": "int64", "boolean": "boolean", "text": "string",
    "varchar": "string", "date": "dateTime", "double": "double",
}  # fmt: skip

# Tabla del modelo: (vista, [(columna, tipo, oculta)])
TABLAS = {
    "Negocio": ("dim_negocio", [("negocio_id", "integer", True), ("slug", "varchar", True),
                                ("negocio", "varchar", False)]),
    "Fecha": ("dim_fecha", [("fecha", "date", False), ("anio", "integer", False),
                            ("mes", "integer", True), ("nombre_mes", "text", False),
                            ("dia_semana", "integer", True), ("nombre_dia", "text", False),
                            ("semana", "date", False)]),
    "Producto": ("dim_producto", [
        ("producto_id", "integer", True), ("negocio_id", "integer", True),
        ("producto", "varchar", False), ("categoria", "text", False), ("precio", "double", False),
        ("tiene_foto", "boolean", False), ("variantes", "bigint", False),
        ("stock_total", "bigint", False), ("variantes_agotadas", "bigint", False),
        ("tiene_descripcion", "boolean", False)]),
    "Respuestas": ("fact_respuesta", [
        ("respuesta_id", "integer", True), ("negocio_id", "integer", True),
        ("conversacion_id", "varchar", True), ("fecha", "date", False), ("hora", "integer", False),
        ("canal", "text", False), ("trafico", "text", False), ("simulada", "boolean", False),
        ("t_total_s", "double", False), ("t_imagen_s", "double", False),
        ("t_recuperacion_s", "double", False), ("t_generacion_s", "double", False),
        ("tokens_entrada", "integer", False), ("tokens_salida", "integer", False),
        ("costo_pen", "double", False), ("modelo", "varchar", False),
        ("tiene_imagen", "boolean", False), ("estrategia_vision", "varchar", False),
        ("tipo_mensaje", "text", False), ("derivacion", "varchar", False),
        ("resultado", "varchar", False), ("dentro_10s", "boolean", False),
        ("fotos_mostradas", "bigint", False), ("productos_recuperados", "bigint", False)]),
    "Conversaciones": ("fact_conversacion", [
        ("conversacion_id", "varchar", True), ("negocio_id", "integer", True),
        ("fecha", "date", False), ("hora", "integer", False), ("canal", "text", False),
        ("trafico", "text", False), ("simulada", "boolean", False),
        ("mensajes_cliente", "bigint", False), ("respuestas", "bigint", False),
        ("envio_foto", "boolean", False), ("vio_productos", "boolean", False),
        ("derivada", "boolean", False), ("intencion_compra", "boolean", False),
        ("vendida", "boolean", False), ("costo_pen", "double", False)]),
    "Avisos": ("fact_aviso", [
        ("aviso_id", "integer", True), ("negocio_id", "integer", True),
        ("conversacion_id", "varchar", True), ("fecha", "date", False), ("hora", "integer", False),
        ("motivo", "text", False), ("resumen", "text", False), ("estado", "text", False),
        ("resultado_venta", "text", False), ("canal", "text", False),
        ("simulada", "boolean", False), ("minutos_atencion", "double", False),
        ("productos_vistos", "bigint", False), ("abrio_whatsapp", "boolean", False)]),
    "Clics": ("fact_clic", [
        ("clic_id", "integer", True), ("negocio_id", "integer", True),
        ("producto_id", "integer", True), ("aviso_id", "integer", True),
        ("fecha", "date", False), ("hora", "integer", False), ("origen", "varchar", False)]),
    "Eventos": ("fact_evento_producto", [
        ("negocio_id", "integer", True), ("producto_id", "integer", True),
        ("fecha", "date", False), ("evento", "text", False)]),
}  # fmt: skip

# Nombre visible de cada columna (el origen sigue siendo la columna de la vista).
NOMBRES = {
    "fecha": "Fecha", "anio": "Año", "mes": "Número de Mes", "nombre_mes": "Mes",
    "dia_semana": "Número de Día", "nombre_dia": "Día de la Semana", "semana": "Semana",
    "negocio_id": "Id de Negocio", "slug": "Identificador", "negocio": "Negocio",
    "producto_id": "Id de Producto", "producto": "Producto", "categoria": "Categoría",
    "precio": "Precio (S/)", "tiene_foto": "Tiene Foto", "variantes": "Variantes",
    "stock_total": "Stock Total", "variantes_agotadas": "Variantes Agotadas",
    "tiene_descripcion": "Tiene Descripción", "respuesta_id": "Id de Respuesta",
    "conversacion_id": "Id de Conversación", "hora": "Hora", "canal": "Canal",
    "trafico": "Tráfico", "simulada": "Simulada", "t_total_s": "Tiempo Total (s)",
    "t_imagen_s": "Tiempo de Imagen (s)", "t_recuperacion_s": "Tiempo de Recuperación (s)",
    "t_generacion_s": "Tiempo de Generación (s)", "tokens_entrada": "Tokens de Entrada",
    "tokens_salida": "Tokens de Salida", "costo_pen": "Costo (S/)", "modelo": "Modelo",
    "tiene_imagen": "Con Imagen", "estrategia_vision": "Estrategia de Visión",
    "tipo_mensaje": "Tipo de Mensaje", "derivacion": "Derivación", "resultado": "Resultado",
    "dentro_10s": "Dentro de 10 s", "fotos_mostradas": "Fotos Mostradas",
    "productos_recuperados": "Productos Recuperados", "mensajes_cliente": "Mensajes del Cliente",
    "respuestas": "N.º de Respuestas", "envio_foto": "Envió Foto",
    "vio_productos": "Vio Productos", "derivada": "Derivada",
    "intencion_compra": "Con Intención de Compra", "vendida": "Vendida",
    "aviso_id": "Id de Aviso", "motivo": "Motivo", "resumen": "Resumen", "estado": "Estado",
    "resultado_venta": "Resultado de la Venta", "minutos_atencion": "Minutos de Atención",
    "productos_vistos": "Productos Vistos", "abrio_whatsapp": "Abrió WhatsApp",
    "clic_id": "Id de Clic", "origen": "Origen", "evento": "Evento",
}  # fmt: skip
CONECTORES = {"de", "del", "la", "el", "los", "las", "por", "y", "e", "o", "a", "al", "en",
              "con", "sin", "para", "según", "antes"}  # fmt: skip
SIN_CAMBIO = {"(s)", "(min)", "s", "p95", "(S/)", "%", "vs."}


def titulo(texto_: str) -> str:
    """Mayúscula inicial en las palabras principales («Costo por Conversación (S/)»)."""
    palabras = texto_.split(" ")
    salida = []
    for k, w in enumerate(palabras):
        limpia = w.strip("():").lower()
        if w in SIN_CAMBIO or limpia in {"s", "p95"} or (k > 0 and limpia in CONECTORES) or not w:
            salida.append(w)
            continue
        i = next((n for n, c in enumerate(w) if c.isalpha()), None)
        salida.append(w if i is None else w[:i] + w[i].upper() + w[i + 1 :])
    return " ".join(salida)


def nombre_columna(col: str) -> str:
    return NOMBRES.get(col, col)


def traducir_dax(expr: str) -> str:
    """Pasa las referencias de la expresión a los nombres visibles del modelo."""
    import re

    expr = re.sub(
        r"(\w+)\[([a-z_0-9]+)\]", lambda g: f"{g.group(1)}[{nombre_columna(g.group(2))}]", expr
    )
    return re.sub(r"(?<![\w\]])\[([^\]]+)\]", lambda g: f"[{titulo(g.group(1))}]", expr)


ORDEN_COLUMNA = {("Fecha", "nombre_dia"): "dia_semana", ("Fecha", "nombre_mes"): "mes"}
FORMATO_COLUMNA = {"date": "dd/mm/yyyy", "double": "#,0.00", "integer": "0", "bigint": "0"}

ENTERO, DECIMAL, SOLES, PORCENTAJE = "#,0", "#,0.00", "#,0.0000", "0.0%"
CLIENTES = 'Conversaciones[trafico] = "Clientes"'
# Medidas por tabla: (nombre, expresión DAX, formato). Atención manual: 7.0 min por conversación
# (M1) y S/ 5.91 por hora (RMV S/ 1 230 ÷ 208 h), como en la tesis.
MEDIDAS = {
    "Conversaciones": [
        ("Conversaciones", f"CALCULATE(COUNTROWS(Conversaciones), {CLIENTES})", ENTERO),
        ("Con productos mostrados",
         "CALCULATE([Conversaciones], Conversaciones[vio_productos] = TRUE())", ENTERO),
        ("Intención de compra",
         "CALCULATE([Conversaciones], Conversaciones[intencion_compra] = TRUE())", ENTERO),
        ("Ventas concretadas",
         "CALCULATE([Conversaciones], Conversaciones[vendida] = TRUE()) + 0",
         ENTERO),
        ("Tasa de intención", "DIVIDE([Intención de compra], [Conversaciones])", PORCENTAJE),
        ("Tasa de cierre", "DIVIDE([Ventas concretadas], [Intención de compra])", PORCENTAJE),
        ("Horas ahorradas", "[Conversaciones] * 7.0 / 60", DECIMAL),
        ("Costo por conversación (S/)", "DIVIDE([Costo clientes (S/)], [Conversaciones])", SOLES),
        ("Costo manual (S/)", "5.91 * 7.0 / 60", SOLES),
        ("Ahorro estimado (S/)", "[Horas ahorradas] * 5.91 - [Costo clientes (S/)]", DECIMAL),
    ],
    "Respuestas": [
        ("Respuestas", "COUNTROWS(Respuestas)", ENTERO),
        ("Tiempo medio (s)", "AVERAGE(Respuestas[t_total_s])", DECIMAL),
        ("Tiempo p95 (s)", "PERCENTILE.INC(Respuestas[t_total_s], 0.95)", DECIMAL),
        ("% dentro de 10 s",
         "DIVIDE(CALCULATE(COUNTROWS(Respuestas), Respuestas[dentro_10s] = TRUE()), "
         "[Respuestas])", PORCENTAJE),
        ("Tasa de error",
         'DIVIDE(CALCULATE(COUNTROWS(Respuestas), Respuestas[resultado] <> "ok"), '
         "[Respuestas]) + 0",
         PORCENTAJE),
        ("Tiempo medio de imagen (s)", "AVERAGE(Respuestas[t_imagen_s])", DECIMAL),
        ("Tiempo medio de recuperación (s)", "AVERAGE(Respuestas[t_recuperacion_s])", DECIMAL),
        ("Tiempo medio de generación (s)", "AVERAGE(Respuestas[t_generacion_s])", DECIMAL),
        ("Tokens por respuesta",
         "DIVIDE(SUM(Respuestas[tokens_entrada]) + SUM(Respuestas[tokens_salida]), "
         "[Respuestas])", ENTERO),
        ("Costo total (S/)", "SUM(Respuestas[costo_pen])", SOLES),
        ("Costo clientes (S/)",
         'CALCULATE([Costo total (S/)], Respuestas[trafico] = "Clientes")', SOLES),
        ("Costo por respuesta (S/)", "DIVIDE([Costo total (S/)], [Respuestas])", SOLES),
        ("Consultas sin productos",
         'CALCULATE(COUNTROWS(Respuestas), Respuestas[productos_recuperados] = 0, '
         'Respuestas[trafico] = "Clientes")', ENTERO),
    ],
    "Avisos": [
        ("Avisos", "COUNTROWS(Avisos)", ENTERO),
        ("Avisos pendientes", 'CALCULATE([Avisos], Avisos[estado] = "Pendiente")', ENTERO),
        ("Consultas derivadas", 'CALCULATE([Avisos], Avisos[motivo] = "Consulta")', ENTERO),
        ("Avisos de compra", 'CALCULATE([Avisos], Avisos[motivo] = "Compra")', ENTERO),
        ("Atención (min)", "MEDIAN(Avisos[minutos_atencion])", DECIMAL),
        ("% abrió WhatsApp",
         'DIVIDE(CALCULATE([Avisos], Avisos[abrio_whatsapp] = TRUE(), Avisos[motivo] = "Compra"),'
         ' CALCULATE([Avisos], Avisos[motivo] = "Compra"))', PORCENTAJE),
    ],
    "Clics": [("Clics a WhatsApp", "COUNTROWS(Clics)", ENTERO)],
    "Eventos": [
        ("Veces consultado", 'CALCULATE(COUNTROWS(Eventos), Eventos[evento] = "Recuperado")',
         ENTERO),
        ("Veces mostrado con foto",
         'CALCULATE(COUNTROWS(Eventos), Eventos[evento] = "Mostrado con foto")', ENTERO),
        ("Vistos antes de comprar",
         'CALCULATE(COUNTROWS(Eventos), Eventos[evento] = "Visto antes de comprar")', ENTERO),
        ("Pedidos por WhatsApp",
         'CALCULATE(COUNTROWS(Eventos), Eventos[evento] = "Pedido por WhatsApp")', ENTERO),
        ("Consultas de agotados",
         "CALCULATE([Veces consultado], Producto[variantes_agotadas] > 0)", ENTERO),
        ("Consultas con agotados", "[Consultas de agotados] + 0", ENTERO),
    ],
    "Producto": [("Productos", "COUNTROWS(Producto)", ENTERO)],
}  # fmt: skip

# (desde, hacia): todas de muchos a uno, filtro en una dirección.
RELACIONES = [
    ("Producto.negocio_id", "Negocio.negocio_id"),
    ("Respuestas.negocio_id", "Negocio.negocio_id"), ("Respuestas.fecha", "Fecha.fecha"),
    ("Conversaciones.negocio_id", "Negocio.negocio_id"), ("Conversaciones.fecha", "Fecha.fecha"),
    ("Avisos.negocio_id", "Negocio.negocio_id"), ("Avisos.fecha", "Fecha.fecha"),
    ("Clics.negocio_id", "Negocio.negocio_id"), ("Clics.fecha", "Fecha.fecha"),
    ("Eventos.producto_id", "Producto.producto_id"), ("Eventos.fecha", "Fecha.fecha"),
]  # fmt: skip


def guid(*partes: str) -> str:
    return str(uuid.uuid5(ESPACIO, "/".join(partes)))


def nombre_tmdl(nombre: str) -> str:
    return nombre if nombre.replace("_", "").isalnum() and nombre.isascii() else f"'{nombre}'"


# Modelo semántico (TMDL) ----------------------------------------------------------------------
def tabla_tmdl(tabla: str, vista: str, columnas: list) -> str:
    t = [f"table {nombre_tmdl(tabla)}", f"\tlineageTag: {guid('tabla', tabla)}", ""]
    for nombre, expr, formato in MEDIDAS.get(tabla, []):
        t += [
            f"\tmeasure {nombre_tmdl(titulo(nombre))} = {traducir_dax(expr)}",
            f"\t\tformatString: {formato}",
            f"\t\tlineageTag: {guid('medida', tabla, nombre)}",
            "",
        ]
    for col, tipo, oculta in columnas:
        oculta = oculta or (col == "fecha" and tabla != "Fecha")  # se usa Fecha[Fecha]
        t += [f"\tcolumn {nombre_tmdl(nombre_columna(col))}", f"\t\tdataType: {TIPOS[tipo]}"]
        if tipo in FORMATO_COLUMNA:
            t.append(f"\t\tformatString: {FORMATO_COLUMNA[tipo]}")
        if oculta:
            t.append("\t\tisHidden")
        t += [
            f"\t\tlineageTag: {guid('columna', tabla, col)}",
            "\t\tsummarizeBy: none",
            f"\t\tsourceColumn: {col}",
        ]
        if (tabla, col) in ORDEN_COLUMNA:
            orden_ = nombre_tmdl(nombre_columna(ORDEN_COLUMNA[(tabla, col)]))
            t.append(f"\t\tsortByColumn: {orden_}")
        t += ["", "\t\tannotation SummarizationSetBy = Automatic", ""]
    t += [
        f"\tpartition {nombre_tmdl(tabla)} = m", "\t\tmode: import", "\t\tsource =",
        "\t\t\t\tlet",
        "\t\t\t\t    Fuente = PostgreSQL.Database(Servidor, BaseDatos),",
        f'\t\t\t\t    Datos = Fuente{{[Schema = "analitica", Item = "{vista}"]}}[Data]',
        "\t\t\t\tin", "\t\t\t\t    Datos", "",
        "\tannotation PBI_ResultType = Table", "",
    ]  # fmt: skip
    return "\n".join(t)


def modelo(raiz: Path) -> None:
    d = raiz / f"{NOMBRE}.SemanticModel"
    (d / "definition" / "tables").mkdir(parents=True)
    escribir(d / "definition.pbism", {
        "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/semanticModel/definitionProperties/1.0.0/schema.json",
        "version": "4.2", "settings": {}})  # fmt: skip
    texto(d / "definition" / "database.tmdl", "database\n\tcompatibilityLevel: 1600\n")
    orden = json.dumps(["Servidor", "BaseDatos", *TABLAS], ensure_ascii=False)
    texto(d / "definition" / "model.tmdl", "\n".join([
        "model Model", "\tculture: es-PE", "\tdefaultPowerBIDataSourceVersion: powerBI_V3",
        "\tsourceQueryCulture: es-PE", "\tdataAccessOptions", "\t\tlegacyRedirects",
        "\t\treturnErrorValuesAsNull", "", f"annotation PBI_QueryOrder = {orden}", "",
        *[f"ref table {nombre_tmdl(t)}" for t in TABLAS], ""]))  # fmt: skip
    texto(d / "definition" / "expressions.tmdl", "\n".join([
        'expression Servidor = "localhost:5433" meta [IsParameterQuery=true, Type="Text", '
        'IsParameterQueryRequired=true]', f"\tlineageTag: {guid('expresion', 'Servidor')}", "",
        "\tannotation PBI_ResultType = Text", "",
        'expression BaseDatos = "vende" meta [IsParameterQuery=true, Type="Text", '
        'IsParameterQueryRequired=true]', f"\tlineageTag: {guid('expresion', 'BaseDatos')}", "",
        "\tannotation PBI_ResultType = Text", ""]))  # fmt: skip
    for tabla, (vista, columnas) in TABLAS.items():
        texto(d / "definition" / "tables" / f"{tabla}.tmdl", tabla_tmdl(tabla, vista, columnas))
    rel = []
    for desde, hacia in RELACIONES:
        t1, c1 = desde.split(".")
        t2, c2 = hacia.split(".")
        rel += [
            f"relationship {guid('relacion', desde, hacia)}",
            f"\tfromColumn: {nombre_tmdl(t1)}.{nombre_tmdl(nombre_columna(c1))}",
            f"\ttoColumn: {nombre_tmdl(t2)}.{nombre_tmdl(nombre_columna(c2))}",
            "",
        ]
    texto(d / "definition" / "relationships.tmdl", "\n".join(rel))


# Reporte (PBIR) -------------------------------------------------------------------------------
ESQ = "https://developer.microsoft.com/json-schemas/fabric/item/report/definition"


def lit(valor) -> dict:
    if isinstance(valor, bool):
        v = "true" if valor else "false"
    elif isinstance(valor, str):
        v = "'" + valor.replace("'", "''") + "'"
    else:
        v = f"{valor}D"
    return {"expr": {"Literal": {"Value": v}}}


def campo(ref: str) -> dict:
    """«Tabla[columna]» o «Tabla.[medida]»: columna o medida del modelo."""
    if ".[" in ref:
        tabla, nombre, clave = ref.split(".[")[0], titulo(ref.split(".[")[1][:-1]), "Measure"
    else:
        tabla, nombre = ref.split("[")[0], nombre_columna(ref.split("[")[1][:-1])
        clave = "Column"
    return {clave: {"Expression": {"SourceRef": {"Entity": tabla}}, "Property": nombre}}


def proyeccion(ref: str) -> dict:
    c = campo(ref)
    clave = next(iter(c))
    tabla, nombre = c[clave]["Expression"]["SourceRef"]["Entity"], c[clave]["Property"]
    return {"field": c, "queryRef": f"{tabla}.{nombre}", "nativeQueryRef": nombre}


ROJO, TINTA, GRIS, BORDE, FONDO = "#D62828", "#262C35", "#E9E9E9", "#D9D9D9", "#F4F4F4"
LOGO = "vende-logo.png"
LOGO_ORIGEN = Path(__file__).parent / "recursos" / LOGO
# Contenido de cada página: fila de tarjetas y dos filas de gráficos, bajo el marco común.
FILA1, FILA2, FILA3 = (196, 86), (292, 200), (502, 202)


def color(c: str) -> dict:
    return {"solid": {"color": lit(c)}}


SIN_MARCO = {
    "title": [{"properties": {"show": lit(False)}}],
    "border": [{"properties": {"show": lit(False)}}],
    "background": [{"properties": {"show": lit(False)}}],
    "dropShadow": [{"properties": {"show": lit(False)}}],
}  # fmt: skip


def contenedor(nombre: str, caja: tuple, z: int, visual_: dict) -> dict:
    x, y, w, h = caja
    return {"$schema": f"{ESQ}/visualContainer/2.0.0/schema.json", "name": nombre,
            "position": {"x": x, "y": y, "z": z, "width": w, "height": h, "tabOrder": z},
            "visual": visual_}  # fmt: skip


def visual(nombre, tipo, caja, roles: dict, titulo_, z, orden=None) -> dict:
    v = {
        "visualType": tipo,
        "query": {"queryState": {rol: {"projections": [proyeccion(r) for r in refs]}
                                 for rol, refs in roles.items()}},
        "drillFilterOtherVisuals": True,
        "visualContainerObjects": {"title": [{"properties": {"show": lit(True),
                                                             "text": lit(titulo(titulo_))}}]},
    }  # fmt: skip
    if orden:
        ref, direccion = orden
        v["query"]["sortDefinition"] = {
            "sort": [{"field": campo(ref), "direction": direccion}],
            "isDefaultSort": False,
        }
    return contenedor(nombre, caja, z, v)


def tarjetas(prefijo: str, medidas: list[str]) -> list:
    y, alto = FILA1
    ancho = (1248 - 12 * (len(medidas) - 1)) / len(medidas)
    return [visual(f"{prefijo}_t{i}", "card", (16 + i * (ancho + 12), y, ancho, alto),
                   {"Values": [m]}, m.split(".[")[1][:-1], 20 + i)
            for i, m in enumerate(medidas)]  # fmt: skip


def texto_visual(nombre, caja, z, valor, tamano, color_texto, alinear="left") -> dict:
    estilo = {"fontWeight": "bold", "fontSize": f"{tamano}pt", "color": color_texto,
              "fontFamily": "Segoe UI"}  # fmt: skip
    return contenedor(nombre, caja, z, {
        "visualType": "textbox",
        "objects": {"general": [{"properties": {"paragraphs": [
            {"textRuns": [{"value": valor, "textStyle": estilo}],
             "horizontalTextAlignment": alinear}]}}]},
        "visualContainerObjects": SIN_MARCO})  # fmt: skip


def selector(nombre, caja, z, ref, titulo) -> dict:
    s = visual(nombre, "slicer", caja, {"Values": [ref]}, titulo, z)
    v = s["visual"]
    v["objects"] = {
        "data": [{"properties": {"mode": lit("Dropdown")}}],
        "header": [{"properties": {"show": lit(True), "text": lit(titulo), "bold": lit(True),
                                   "fontColor": color(TINTA), "textSize": lit(11)}}],
    }  # fmt: skip
    v["visualContainerObjects"] = SIN_MARCO
    v["syncGroup"] = {"groupName": titulo, "fieldChanges": True, "filterChanges": True}
    return s


def marco(i: int, total: int, destacada: tuple[str, str]) -> list:
    """Banda roja con el logo, número de página, filtros sincronizados, indicador destacado y
    botones de navegación entre páginas."""
    banda = contenedor("marco_banda", (0, 0, 1280, 64), 1, {
        "visualType": "shape",
        "objects": {"shape": [{"properties": {"tileShape": lit("rectangle")}}],
                    "fill": [{"properties": {"show": lit(True), "fillColor": color(ROJO)}}],
                    "outline": [{"properties": {"show": lit(False)}}]},
        "visualContainerObjects": SIN_MARCO})  # fmt: skip
    logo = contenedor("marco_logo", (1204, 4, 62, 56), 3, {
        "visualType": "image",
        "objects": {"general": [{"properties": {"imageUrl": {"expr": {"ResourcePackageItem": {
            "PackageName": "RegisteredResources", "PackageType": 1, "ItemName": LOGO}}}}}],
            "imageScaling": [{"properties": {"imageScalingType": lit("Fit")}}]},
        "visualContainerObjects": SIN_MARCO})  # fmt: skip
    ref, etiqueta = destacada
    indicador = visual("marco_kpi", "card", (1000, 68, 264, 72), {"Values": [ref]}, etiqueta, 6)
    indicador["visual"]["visualContainerObjects"] = SIN_MARCO
    indicador["visual"]["objects"] = {
        "labels": [{"properties": {"color": color(TINTA), "fontSize": lit(20)}}],
        "categoryLabels": [{"properties": {"show": lit(True), "color": color("#595959")}}],
    }
    navegador = contenedor("marco_paginas", (16, 142, 1248, 42), 7, {
        "visualType": "pageNavigator",
        "objects": {
            "fill": [{"properties": {"show": lit(True), "fillColor": color(GRIS)},
                      "selector": {"id": "default"}},
                     {"properties": {"fillColor": color(ROJO)}, "selector": {"id": "selected"}},
                     {"properties": {"fillColor": color("#D4D4D4")}, "selector": {"id": "hover"}}],
            "text": [{"properties": {"show": lit(True), "fontColor": color(TINTA),
                                     "fontSize": lit(12)}, "selector": {"id": "default"}},
                     {"properties": {"fontColor": color("#FFFFFF"), "bold": lit(True)},
                      "selector": {"id": "selected"}}],
            "shape": [{"properties": {"tileShape": lit("rectangleRounded"), "roundEdge": lit(8)}}],
            "outline": [{"properties": {"show": lit(False)}}]},
        "visualContainerObjects": SIN_MARCO})  # fmt: skip
    return [
        banda,
        logo,
        navegador,
        indicador,
        texto_visual(
            "marco_titulo", (16, 6, 760, 54), 2, "Panel de ventas del asistente", 18, "#FFFFFF"
        ),
        texto_visual("marco_numero", (8, 72, 88, 60), 4, f"{i}/{total}", 22, ROJO),
        selector("marco_negocio", (96, 72, 260, 60), 5, "Negocio[negocio]", "Negocio"),
        selector("marco_mes", (370, 72, 200, 60), 5, "Fecha[nombre_mes]", "Mes"),
        selector("marco_dia", (584, 72, 200, 60), 5, "Fecha[nombre_dia]", "Día de la Semana"),
    ]


C, R, A, K, E, P, F = ("Conversaciones", "Respuestas", "Avisos", "Clics", "Eventos", "Producto",
                       "Fecha")  # fmt: skip


def m(tabla, nombre):
    return f"{tabla}.[{nombre}]"


def cajas(fila, *anchos) -> list[tuple]:
    """Cajas de una fila de gráficos, de izquierda a derecha, con 16 px entre ellas."""
    y, alto = fila
    x, salida = 16, []
    for w in anchos:
        salida.append((x, y, w, alto))
        x += w + 16
    return salida


PAGINAS = [
    ("resumen", "Resumen del negocio", (m(C, "Conversaciones"), "Conversaciones"),
     tarjetas("res", [
        m(C, "Conversaciones"), m(C, "Intención de compra"), m(C, "Ventas concretadas"),
        m(C, "Horas ahorradas"), m(C, "Costo por conversación (S/)")]) + [
        visual("res_dia", "lineChart", cajas(FILA2, 800, 432)[0],
               {"Category": ["Fecha[fecha]"], "Y": [m(C, "Conversaciones"),
                                                    m(C, "Intención de compra")]},
               "Conversaciones por día", 30),
        visual("res_sem", "clusteredColumnChart", cajas(FILA2, 800, 432)[1],
               {"Category": ["Fecha[nombre_dia]"], "Y": [m(C, "Conversaciones")]},
               "Por día de la semana", 31),
        visual("res_hora", "clusteredColumnChart", cajas(FILA3, 800, 432)[0],
               {"Category": ["Conversaciones[hora]"], "Y": [m(C, "Conversaciones")]},
               "Conversaciones por hora (Lima)", 32),
        visual("res_canal", "donutChart", cajas(FILA3, 800, 432)[1],
               {"Category": ["Conversaciones[canal]"], "Y": [m(C, "Conversaciones")]},
               "Por canal", 33),
    ]),
    ("embudo", "Embudo de venta", (m(C, "Tasa de cierre"), "Tasa de cierre"), tarjetas("emb", [
        m(C, "Tasa de intención"), m(C, "Tasa de cierre"), m(A, "Atención (min)"),
        m(A, "% abrió WhatsApp"), m(A, "Avisos pendientes"), m(K, "Clics a WhatsApp")]) + [
        visual("emb_barras", "clusteredBarChart", cajas(FILA2, 616, 616)[0],
               {"Y": [m(C, "Conversaciones"), m(C, "Con productos mostrados"),
                      m(C, "Intención de compra"), m(C, "Ventas concretadas")]},
               "De la conversación a la venta", 30),
        visual("emb_res", "donutChart", cajas(FILA2, 616, 616)[1],
               {"Category": ["Avisos[resultado_venta]"], "Y": [m(A, "Avisos de compra")]},
               "Resultado de los avisos de compra", 31),
        visual("emb_tabla", "tableEx", cajas(FILA3, 1248)[0],
               {"Values": ["Fecha[fecha]", "Avisos[motivo]", "Avisos[resumen]", "Avisos[estado]",
                           "Avisos[resultado_venta]", "Avisos[minutos_atencion]",
                           "Avisos[productos_vistos]"]},
               "Avisos al dueño", 32, ("Fecha[fecha]", "Descending")),
    ]),
    ("demanda", "Demanda", (m(E, "Veces consultado"), "Consultas por productos"), tarjetas("dem", [
        m(E, "Veces consultado"), m(E, "Pedidos por WhatsApp"), m(A, "Consultas derivadas"),
        m(E, "Consultas con agotados")]) + [
        visual("dem_prod", "clusteredBarChart", cajas(FILA2, 616, 616)[0],
               {"Category": ["Producto[producto]"], "Y": [m(E, "Veces consultado")]},
               "Productos más consultados", 30, (m(E, "Veces consultado"), "Descending")),
        visual("dem_cat", "clusteredColumnChart", cajas(FILA2, 616, 616)[1],
               {"Category": ["Producto[categoria]"],
                "Y": [m(E, "Veces consultado"), m(E, "Pedidos por WhatsApp")]},
               "Demanda por categoría", 31, (m(E, "Veces consultado"), "Descending")),
        visual("dem_agot", "tableEx", cajas(FILA3, 560, 672)[0],
               {"Values": ["Producto[producto]", "Producto[variantes_agotadas]",
                           "Producto[stock_total]", m(E, "Consultas de agotados")]},
               "Demanda perdida: variantes agotadas", 32,
               (m(E, "Consultas de agotados"), "Descending")),
        visual("dem_cons", "tableEx", cajas(FILA3, 560, 672)[1],
               {"Values": ["Avisos[resumen]", m(A, "Consultas derivadas")]},
               "Demanda perdida: consultas sin respuesta del agente", 33),
    ]),
    ("desempeno", "Desempeño técnico", (m(R, "Tiempo medio (s)"), "Tiempo medio (s)"),
     tarjetas("des", [
        m(R, "Tiempo medio (s)"), m(R, "Tiempo p95 (s)"), m(R, "% dentro de 10 s"),
        m(R, "Tasa de error"), m(R, "Respuestas"), m(R, "Tokens por respuesta")]) + [
        visual("des_etapas", "clusteredColumnChart", cajas(FILA2, 616, 616)[0],
               {"Category": ["Respuestas[tipo_mensaje]"],
                "Y": [m(R, "Tiempo medio de imagen (s)"), m(R, "Tiempo medio de recuperación (s)"),
                      m(R, "Tiempo medio de generación (s)")]},
               "Tiempo por etapa (s)", 30),
        visual("des_canal", "clusteredColumnChart", cajas(FILA2, 616, 616)[1],
               {"Category": ["Respuestas[canal]"], "Y": [m(R, "Tiempo medio (s)")]},
               "Tiempo medio por canal (s)", 31),
        visual("des_dia", "lineChart", cajas(FILA3, 816, 416)[0],
               {"Category": ["Fecha[fecha]"],
                "Y": [m(R, "Tiempo medio (s)"), m(R, "Tiempo p95 (s)")]},
               "Tiempo de respuesta por día (límite: 10 s)", 32),
        visual("des_trafico", "donutChart", cajas(FILA3, 816, 416)[1],
               {"Category": ["Respuestas[trafico]"], "Y": [m(R, "Respuestas")]},
               "Respuestas por tipo de tráfico", 33),
    ]),
    ("costo", "Costo", (m(C, "Costo por conversación (S/)"), "Costo por conversación (S/)"),
     tarjetas("cos", [
        m(R, "Costo total (S/)"), m(R, "Costo por respuesta (S/)"),
        m(C, "Costo por conversación (S/)"), m(C, "Costo manual (S/)"),
        m(C, "Ahorro estimado (S/)")]) + [
        visual("cos_dia", "lineChart", cajas(FILA2, 816, 416)[0],
               {"Category": ["Fecha[fecha]"], "Y": [m(R, "Costo total (S/)")]},
               "Costo de modelos por día (S/)", 30),
        visual("cos_modelo", "clusteredColumnChart", cajas(FILA2, 816, 416)[1],
               {"Category": ["Respuestas[modelo]"], "Y": [m(R, "Costo por respuesta (S/)")]},
               "Costo por respuesta según modelo (S/)", 31),
        visual("cos_semana", "tableEx", cajas(FILA3, 1248)[0],
               {"Values": ["Fecha[semana]", m(C, "Conversaciones"), m(R, "Costo clientes (S/)"),
                           m(C, "Costo por conversación (S/)"), m(C, "Horas ahorradas"),
                           m(C, "Ahorro estimado (S/)")]},
               "Costo y ahorro por semana", 32, ("Fecha[semana]", "Descending")),
    ]),
]  # fmt: skip


def solido(c: str) -> dict:
    return {"solid": {"color": c}}


TEMA = {
    "name": "Vende",
    "dataColors": [ROJO, TINTA, "#F2A541", "#8C939D", "#E76F51", "#5C6B7A", "#F4C7C3",
                   "#9D0208"],
    "background": "#FFFFFF", "foreground": TINTA, "tableAccent": ROJO,
    "textClasses": {
        "title": {"fontFace": "Segoe UI Semibold", "fontSize": 12, "color": TINTA},
        "label": {"fontFace": "Segoe UI", "fontSize": 10, "color": TINTA},
        "callout": {"fontFace": "Segoe UI Semibold", "fontSize": 26, "color": TINTA},
    },
    "visualStyles": {
        "*": {"*": {
            "title": [{"show": True, "bold": True, "fontSize": 12, "fontColor": solido(TINTA)}],
            "background": [{"show": True, "color": solido("#FFFFFF"), "transparency": 0}],
            "border": [{"show": True, "color": solido(BORDE), "radius": 10, "width": 1}],
            "dropShadow": [{"show": False}],
            "padding": [{"top": 8, "bottom": 8, "left": 12, "right": 12}],
        }},
        "page": {"*": {
            "background": [{"color": solido(FONDO), "transparency": 0}],
            "outspace": [{"color": solido(FONDO), "transparency": 0}],
        }},
        "lineChart": {"*": {
            "lineStyles": [{"strokeWidth": 1.5, "showMarker": True, "markerSize": 4}],
            "legend": [{"show": True, "position": "TopLeft"}],
            "valueAxis": [{"gridlineStyle": "dotted"}],
        }},
        "clusteredColumnChart": {"*": {"legend": [{"show": True, "position": "TopLeft"}]}},
        "clusteredBarChart": {"*": {"legend": [{"show": True, "position": "TopLeft"}]}},
        "tableEx": {"*": {
            "columnHeaders": [{"bold": True, "fontColor": solido(TINTA), "outline": "BottomOnly",
                               "outlineColor": solido(ROJO)}],
            "total": [{"bold": True}],
            "grid": [{"gridHorizontal": True, "gridHorizontalColor": solido("#EEEEEE"),
                      "gridVertical": True, "gridVerticalColor": solido("#EEEEEE")}],
        }},
        "card": {"*": {
            "labels": [{"color": solido(ROJO), "fontSize": 24}],
            "categoryLabels": [{"show": False}],
        }},
    },
}  # fmt: skip


def reporte(raiz: Path) -> None:
    d = raiz / f"{NOMBRE}.Report"
    defi = d / "definition"
    escribir(d / "definition.pbir", {
        "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definitionProperties/2.0.0/schema.json",
        "version": "4.0",
        "datasetReference": {"byPath": {"path": f"../{NOMBRE}.SemanticModel"}}})  # fmt: skip
    escribir(defi / "version.json", {"$schema": f"{ESQ}/versionMetadata/1.0.0/schema.json",
                                     "version": "2.0.0"})  # fmt: skip
    escribir(defi / "report.json", {
        "$schema": f"{ESQ}/report/3.0.0/schema.json",
        "themeCollection": {"customTheme": {
            "name": "VendeTema.json", "type": "RegisteredResources",
            "reportVersionAtImport": {"visual": "2.0.0", "report": "3.0.0", "page": "2.0.0"}}},
        "resourcePackages": [{"name": "RegisteredResources", "type": "RegisteredResources",
                              "items": [{"name": "VendeTema.json", "path": "VendeTema.json",
                                         "type": "CustomTheme"},
                                        {"name": LOGO, "path": LOGO, "type": "Image"}]}],
    })  # fmt: skip
    recursos = d / "StaticResources" / "RegisteredResources"
    escribir(recursos / "VendeTema.json", TEMA)
    shutil.copy(LOGO_ORIGEN, recursos / LOGO)
    escribir(defi / "pages" / "pages.json", {
        "$schema": f"{ESQ}/pagesMetadata/1.0.0/schema.json",
        "pageOrder": [p[0] for p in PAGINAS], "activePageName": PAGINAS[0][0]})  # fmt: skip
    for i, (nombre, titulo, destacada, visuales) in enumerate(PAGINAS, 1):
        pd = defi / "pages" / nombre
        escribir(pd / "page.json", {"$schema": f"{ESQ}/page/2.0.0/schema.json", "name": nombre,
                                    "displayName": titulo, "displayOption": "FitToPage",
                                    "height": 720, "width": 1280})  # fmt: skip
        for v in marco(i, len(PAGINAS), destacada) + visuales:
            escribir(pd / "visuals" / v["name"] / "visual.json", v)


def escribir(ruta: Path, datos: dict) -> None:
    texto(ruta, json.dumps(datos, ensure_ascii=False, indent=2) + "\n")


def texto(ruta: Path, contenido: str) -> None:
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_text(contenido, encoding="utf-8", newline="\n")


def main() -> None:
    raiz = DESTINO
    for parte in (f"{NOMBRE}.SemanticModel", f"{NOMBRE}.Report"):
        shutil.rmtree(raiz / parte, ignore_errors=True)
    modelo(raiz)
    reporte(raiz)
    escribir(raiz / f"{NOMBRE}.pbip", {
        "$schema": "https://developer.microsoft.com/json-schemas/fabric/pbip/pbipProperties/1.0.0/schema.json",
        "version": "1.0", "artifacts": [{"report": {"path": f"{NOMBRE}.Report"}}],
        "settings": {"enableAutoRecovery": True}})  # fmt: skip
    texto(raiz / ".gitignore", "**/.pbi/localSettings.json\n**/.pbi/cache.abf\n")
    print(f"Proyecto generado en {raiz / (NOMBRE + '.pbip')}")


if __name__ == "__main__":
    main()
