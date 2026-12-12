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
        ("Costo manual por conversación (S/)", "5.91 * 7.0 / 60", SOLES),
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
        ("Tiempo de imagen (s)", "AVERAGE(Respuestas[t_imagen_s])", DECIMAL),
        ("Tiempo de recuperación (s)", "AVERAGE(Respuestas[t_recuperacion_s])", DECIMAL),
        ("Tiempo de generación (s)", "AVERAGE(Respuestas[t_generacion_s])", DECIMAL),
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
        ("Minutos de atención (mediana)", "MEDIAN(Avisos[minutos_atencion])", DECIMAL),
        ("% abrió WhatsApp",
         'DIVIDE(CALCULATE([Avisos], Avisos[abrio_whatsapp] = TRUE(), Avisos[motivo] = "Compra"),'
         ' CALCULATE([Avisos], Avisos[motivo] = "Compra"))', PORCENTAJE),
    ],
    "Clics": [("Clics a WhatsApp", "COUNTROWS(Clics)", ENTERO)],
    "Eventos": [
        ("Veces recuperado", 'CALCULATE(COUNTROWS(Eventos), Eventos[evento] = "Recuperado")',
         ENTERO),
        ("Veces mostrado con foto",
         'CALCULATE(COUNTROWS(Eventos), Eventos[evento] = "Mostrado con foto")', ENTERO),
        ("Vistos antes de comprar",
         'CALCULATE(COUNTROWS(Eventos), Eventos[evento] = "Visto antes de comprar")', ENTERO),
        ("Pedidos por WhatsApp",
         'CALCULATE(COUNTROWS(Eventos), Eventos[evento] = "Pedido por WhatsApp")', ENTERO),
        ("Consultas de agotados",
         "CALCULATE([Veces recuperado], Producto[variantes] > 0, Producto[stock_total] = 0)",
         ENTERO),
        ("Agotados consultados", "[Consultas de agotados] + 0", ENTERO),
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
            f"\tmeasure {nombre_tmdl(nombre)} = {expr}",
            f"\t\tformatString: {formato}",
            f"\t\tlineageTag: {guid('medida', tabla, nombre)}",
            "",
        ]
    for col, tipo, oculta in columnas:
        t += [f"\tcolumn {col}", f"\t\tdataType: {TIPOS[tipo]}"]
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
            t.append(f"\t\tsortByColumn: {ORDEN_COLUMNA[(tabla, col)]}")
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
            f"\tfromColumn: {nombre_tmdl(t1)}.{c1}",
            f"\ttoColumn: {nombre_tmdl(t2)}.{c2}",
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
        tabla, nombre, clave = ref.split(".[")[0], ref.split(".[")[1][:-1], "Measure"
    else:
        tabla, nombre, clave = ref.split("[")[0], ref.split("[")[1][:-1], "Column"
    return {clave: {"Expression": {"SourceRef": {"Entity": tabla}}, "Property": nombre}}


def proyeccion(ref: str) -> dict:
    c = campo(ref)
    clave = next(iter(c))
    tabla, nombre = c[clave]["Expression"]["SourceRef"]["Entity"], c[clave]["Property"]
    return {"field": c, "queryRef": f"{tabla}.{nombre}", "nativeQueryRef": nombre}


def visual(nombre, tipo, caja, roles: dict, titulo, z, orden=None) -> dict:
    x, y, w, h = caja
    v = {
        "visualType": tipo,
        "query": {"queryState": {rol: {"projections": [proyeccion(r) for r in refs]}
                                 for rol, refs in roles.items()}},
        "drillFilterOtherVisuals": True,
        "visualContainerObjects": {"title": [{"properties": {
            "show": lit(True), "text": lit(titulo), "fontSize": lit(12)}}]},
    }  # fmt: skip
    if orden:
        ref, direccion = orden
        v["query"]["sortDefinition"] = {
            "sort": [{"field": campo(ref), "direction": direccion}],
            "isDefaultSort": False,
        }
    return {"$schema": f"{ESQ}/visualContainer/2.0.0/schema.json", "name": nombre,
            "position": {"x": x, "y": y, "z": z, "width": w, "height": h, "tabOrder": z},
            "visual": v}  # fmt: skip


def tarjetas(prefijo: str, medidas: list[str], y=16, alto=100) -> list:
    ancho = (1248 - 10 * (len(medidas) - 1)) / len(medidas)
    return [visual(f"{prefijo}_t{i}", "card", (16 + i * (ancho + 10), y, ancho, alto),
                   {"Values": [m]}, m.split(".[")[1][:-1], i)
            for i, m in enumerate(medidas)]  # fmt: skip


C, R, A, K, E, P, F = ("Conversaciones", "Respuestas", "Avisos", "Clics", "Eventos", "Producto",
                       "Fecha")  # fmt: skip


def m(tabla, nombre):
    return f"{tabla}.[{nombre}]"


PAGINAS = [
    ("resumen", "Resumen del negocio", tarjetas("res", [
        m(C, "Conversaciones"), m(C, "Intención de compra"), m(C, "Ventas concretadas"),
        m(C, "Horas ahorradas"), m(C, "Costo por conversación (S/)")]) + [
        visual("res_neg", "slicer", (16, 130, 240, 270), {"Values": ["Negocio[negocio]"]},
               "Negocio", 10),
        visual("res_dia", "lineChart", (272, 130, 600, 270),
               {"Category": ["Fecha[fecha]"], "Y": [m(C, "Conversaciones")]},
               "Conversaciones por día", 11),
        visual("res_sem", "clusteredColumnChart", (888, 130, 376, 270),
               {"Category": ["Fecha[nombre_dia]"], "Y": [m(C, "Conversaciones")]},
               "Por día de la semana", 12),
        visual("res_hora", "clusteredColumnChart", (16, 416, 856, 288),
               {"Category": ["Conversaciones[hora]"], "Y": [m(C, "Conversaciones")]},
               "Conversaciones por hora (Lima)", 13),
        visual("res_canal", "donutChart", (888, 416, 376, 288),
               {"Category": ["Conversaciones[canal]"], "Y": [m(C, "Conversaciones")]},
               "Por canal", 14),
    ]),
    ("embudo", "Embudo de venta", tarjetas("emb", [
        m(C, "Tasa de intención"), m(C, "Tasa de cierre"), m(A, "Minutos de atención (mediana)"),
        m(A, "% abrió WhatsApp"), m(A, "Avisos pendientes"), m(K, "Clics a WhatsApp")]) + [
        visual("emb_barras", "clusteredBarChart", (16, 130, 620, 270),
               {"Y": [m(C, "Conversaciones"), m(C, "Con productos mostrados"),
                      m(C, "Intención de compra"), m(C, "Ventas concretadas")]},
               "De la conversación a la venta", 10),
        visual("emb_res", "donutChart", (652, 130, 612, 270),
               {"Category": ["Avisos[resultado_venta]"], "Y": [m(A, "Avisos de compra")]},
               "Resultado de los avisos de compra", 11),
        visual("emb_tabla", "tableEx", (16, 416, 1248, 288),
               {"Values": ["Fecha[fecha]", "Avisos[motivo]", "Avisos[resumen]", "Avisos[estado]",
                           "Avisos[resultado_venta]", "Avisos[minutos_atencion]",
                           "Avisos[productos_vistos]"]},
               "Avisos al dueño", 12, ("Fecha[fecha]", "Descending")),
    ]),
    ("demanda", "Demanda", tarjetas("dem", [
        m(E, "Veces recuperado"), m(E, "Pedidos por WhatsApp"), m(A, "Consultas derivadas"),
        m(E, "Agotados consultados")]) + [
        visual("dem_prod", "clusteredBarChart", (16, 130, 620, 300),
               {"Category": ["Producto[producto]"], "Y": [m(E, "Veces recuperado")]},
               "Productos más consultados", 10, (m(E, "Veces recuperado"), "Descending")),
        visual("dem_cat", "clusteredColumnChart", (652, 130, 612, 300),
               {"Category": ["Producto[categoria]"],
                "Y": [m(E, "Veces recuperado"), m(E, "Pedidos por WhatsApp")]},
               "Demanda por categoría", 11, (m(E, "Veces recuperado"), "Descending")),
        visual("dem_agot", "tableEx", (16, 446, 420, 258),
               {"Values": ["Producto[producto]", "Producto[stock_total]",
                           m(E, "Consultas de agotados")]},
               "Demanda perdida: agotados consultados", 12),
        visual("dem_cons", "tableEx", (452, 446, 812, 258),
               {"Values": ["Avisos[resumen]", m(A, "Consultas derivadas")]},
               "Demanda perdida: lo que el agente no supo responder", 13),
    ]),
    ("desempeno", "Desempeño técnico", tarjetas("des", [
        m(R, "Tiempo medio (s)"), m(R, "Tiempo p95 (s)"), m(R, "% dentro de 10 s"),
        m(R, "Tasa de error"), m(R, "Respuestas"), m(R, "Tokens por respuesta")]) + [
        visual("des_etapas", "clusteredColumnChart", (16, 130, 620, 280),
               {"Category": ["Respuestas[tipo_mensaje]"],
                "Y": [m(R, "Tiempo de imagen (s)"), m(R, "Tiempo de recuperación (s)"),
                      m(R, "Tiempo de generación (s)")]},
               "Tiempo por etapa (s)", 10),
        visual("des_canal", "clusteredColumnChart", (652, 130, 612, 280),
               {"Category": ["Respuestas[canal]"], "Y": [m(R, "Tiempo medio (s)")]},
               "Tiempo medio por canal (s)", 11),
        visual("des_dia", "lineChart", (16, 426, 820, 278),
               {"Category": ["Fecha[fecha]"],
                "Y": [m(R, "Tiempo medio (s)"), m(R, "Tiempo p95 (s)")]},
               "Tiempo de respuesta por día (límite: 10 s)", 12),
        visual("des_trafico", "donutChart", (852, 426, 412, 278),
               {"Category": ["Respuestas[trafico]"], "Y": [m(R, "Respuestas")]},
               "Respuestas por tipo de tráfico", 13),
    ]),
    ("costo", "Costo", tarjetas("cos", [
        m(R, "Costo total (S/)"), m(R, "Costo por respuesta (S/)"),
        m(C, "Costo por conversación (S/)"), m(C, "Costo manual por conversación (S/)"),
        m(C, "Ahorro estimado (S/)")]) + [
        visual("cos_dia", "lineChart", (16, 130, 820, 280),
               {"Category": ["Fecha[fecha]"], "Y": [m(R, "Costo total (S/)")]},
               "Costo de modelos por día (S/)", 10),
        visual("cos_modelo", "clusteredColumnChart", (852, 130, 412, 280),
               {"Category": ["Respuestas[modelo]"], "Y": [m(R, "Costo por respuesta (S/)")]},
               "Costo por respuesta según modelo (S/)", 11),
        visual("cos_semana", "tableEx", (16, 426, 1248, 278),
               {"Values": ["Fecha[semana]", m(C, "Conversaciones"), m(R, "Costo clientes (S/)"),
                           m(C, "Costo por conversación (S/)"), m(C, "Horas ahorradas"),
                           m(C, "Ahorro estimado (S/)")]},
               "Costo y ahorro por semana", 12, ("Fecha[semana]", "Descending")),
    ]),
]  # fmt: skip

TEMA = {
    "name": "Vende",
    "dataColors": ["#9E1B22", "#262C35", "#C9A227", "#4F7CAC", "#6B8E4E", "#8C939D",
                   "#D96C3B", "#7A4E9E"],
    "background": "#FFFFFF", "foreground": "#262C35", "tableAccent": "#9E1B22",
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
                                         "type": "CustomTheme"}]}],
    })  # fmt: skip
    escribir(d / "StaticResources" / "RegisteredResources" / "VendeTema.json", TEMA)
    escribir(defi / "pages" / "pages.json", {
        "$schema": f"{ESQ}/pagesMetadata/1.0.0/schema.json",
        "pageOrder": [p[0] for p in PAGINAS], "activePageName": PAGINAS[0][0]})  # fmt: skip
    for nombre, titulo, visuales in PAGINAS:
        pd = defi / "pages" / nombre
        escribir(pd / "page.json", {"$schema": f"{ESQ}/page/2.0.0/schema.json", "name": nombre,
                                    "displayName": titulo, "displayOption": "FitToPage",
                                    "height": 720, "width": 1280})  # fmt: skip
        for v in visuales:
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
