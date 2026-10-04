import csv
import json
import sys
from collections import Counter
from pathlib import Path

import pytest

from app.evaluacion import corpus as cp
from tests.conftest import RAIZ

SINTETICO = RAIZ / "datos_demo" / "corpus_sintetico" / "consultas.csv"


def escribir(ruta: Path, filas: list[dict], columnas=cp.COLUMNAS, bom=False) -> Path:
    with ruta.open("w", encoding="utf-8-sig" if bom else "utf-8", newline="") as f:
        w = csv.DictWriter(f, columnas)
        w.writeheader()
        for fila in filas:
            w.writerow({c: fila.get(c, "") for c in columnas})
    return ruta


def fila(id_, tipo="precio", **campos):
    base = {"id": id_, "negocio": "tienda-prueba", "tipo_consulta": tipo, "texto": "¿precio?",
            "respuesta_referencia": "S/ 10", "productos_esperados": ""}  # fmt: skip
    return {**base, **campos}


def corpus_por_tipo(n_por_tipo: dict[str, int]) -> list[cp.Consulta]:
    return [
        cp.Consulta(f"{t[:3]}{i:03}", "n", t, "x", "", "r", (), None)
        for t, n in n_por_tipo.items()
        for i in range(n)
    ]


# Lectura y validación ---------------------------------------------------------------------
def test_corpus_sintetico_es_valido():
    consultas = cp.leer_corpus(SINTETICO)
    assert len(consultas) == 60
    assert Counter(c.tipo for c in consultas) == {t: 12 for t in cp.TIPOS}
    con_foto = [c for c in consultas if c.tipo == "imagen"]
    assert all(c.imagen.is_file() for c in con_foto)
    sin_productos = next(c for c in consultas if c.id == "R11")
    assert sin_productos.productos_esperados == ()
    assert next(c for c in consultas if c.id == "P06").productos_esperados == (
        "Jean skinny tiro alto",
        "Polo básico cuello redondo",
    )


def test_acepta_bom_tildes_y_mayusculas(tmp_path):
    ruta = escribir(
        tmp_path / "c.csv",
        [fila("1", "Características"), fila("2", " PRECIO ", particion="")],
        bom=True,
    )
    assert [c.tipo for c in cp.leer_corpus(ruta)] == ["caracteristicas", "precio"]


def test_reune_todos_los_errores_con_su_linea(tmp_path):
    (tmp_path / "foto.jpg").write_bytes(b"x")
    ruta = escribir(
        tmp_path / "c.csv",
        [
            fila("1"),
            fila("1"),  # repetido
            fila("", tipo="talla"),  # sin id, tipo inválido
            fila("4", tipo="imagen"),  # sin ruta_imagen
            fila("5", tipo="imagen", ruta_imagen="no_existe.jpg"),
            fila("6", ruta_imagen="foto.jpg"),  # foto en una consulta de texto
            fila("7", texto="", respuesta_referencia=""),
            fila("8", particion="prueba"),
            fila("9", tipo="imagen", texto="", ruta_imagen="foto.jpg"),  # válida
        ],
    )
    with pytest.raises(cp.ErrorCorpus) as error:
        cp.leer_corpus(ruta)
    mensajes = "\n".join(error.value.errores)
    for esperado in [
        "Línea 3 (id 1): id repetido",
        "Línea 4 (id —): falta el id",
        "tipo «talla» no válido",
        "Línea 5 (id 4): una consulta de tipo imagen necesita ruta_imagen",
        "no existe la imagen no_existe.jpg",
        "Línea 7 (id 6): solo las consultas de tipo imagen llevan ruta_imagen",
        "Línea 8 (id 7): falta el texto de la consulta",
        "Línea 8 (id 7): falta la respuesta de referencia",
        "partición «prueba» no válida",
    ]:
        assert esperado in mensajes
    assert "id 9" not in mensajes


def test_faltan_columnas(tmp_path):
    ruta = escribir(tmp_path / "c.csv", [], columnas=("id", "texto"))
    with pytest.raises(cp.ErrorCorpus, match="Faltan columnas: negocio, tipo_consulta"):
        cp.leer_corpus(ruta)


def test_particion_parcial_es_error(tmp_path):
    ruta = escribir(tmp_path / "c.csv", [fila("1", particion="desarrollo"), fila("2")])
    with pytest.raises(cp.ErrorCorpus, match="particiona todo el corpus"):
        cp.leer_corpus(ruta)


def test_escribir_y_leer_conserva_el_corpus(tmp_path):
    consultas = cp.particionar(cp.leer_corpus(SINTETICO), 0.2, 1)
    # Misma carpeta que el original para que las rutas de imagen sigan siendo válidas.
    salida = SINTETICO.parent / f"_prueba_{tmp_path.name}.csv"
    try:
        cp.escribir_corpus(consultas, salida)
        assert cp.leer_corpus(salida) == consultas
    finally:
        salida.unlink(missing_ok=True)


# Partición --------------------------------------------------------------------------------
def test_particion_estratificada_20_80():
    n = {"disponibilidad": 30, "caracteristicas": 25, "precio": 20, "recomendacion": 7,
         "imagen": 122}  # fmt: skip
    consultas = cp.particionar(corpus_por_tipo(n), 0.2, 20261004)
    desarrollo = Counter(c.tipo for c in consultas if c.particion == "desarrollo")
    # round(n × 0.2) por tipo: 6, 5, 4, 1.4 → 1 y 24.4 → 24.
    assert desarrollo == {"disponibilidad": 6, "caracteristicas": 5, "precio": 4,
                          "recomendacion": 1, "imagen": 24}  # fmt: skip
    assert all(c.particion in cp.PARTICIONES for c in consultas)
    # Conserva la proporción de consultas con imagen en ambos subconjuntos.
    for p in cp.PARTICIONES:
        sub = [c for c in consultas if c.particion == p]
        proporcion = sum(c.tipo == "imagen" for c in sub) / len(sub)
        assert abs(proporcion - 122 / 204) < 0.01


def test_redondeo_hacia_arriba_en_la_mitad():
    # 2.5 → 3 (round() de Python daría 2).
    consultas = cp.particionar(corpus_por_tipo({"precio": 5}), 0.5, 1)
    assert sum(c.particion == "desarrollo" for c in consultas) == 3


def test_particion_reproducible_y_dependiente_de_la_semilla():
    base = corpus_por_tipo({t: 20 for t in cp.TIPOS})

    def ids_desarrollo(consultas, semilla):
        return {
            c.id for c in cp.particionar(consultas, 0.2, semilla) if c.particion == "desarrollo"
        }

    assert ids_desarrollo(base, 7) == ids_desarrollo(list(reversed(base)), 7)
    assert ids_desarrollo(base, 7) != ids_desarrollo(base, 8)
    # Conserva el orden de entrada.
    assert [c.id for c in cp.particionar(base, 0.2, 7)] == [c.id for c in base]


def test_no_rehace_una_particion():
    particionado = cp.particionar(corpus_por_tipo({"precio": 5}), 0.2, 1)
    with pytest.raises(cp.ErrorCorpus, match="ya está particionado"):
        cp.particionar(particionado, 0.2, 1)


def test_config_de_evaluacion_del_repositorio():
    config = cp.cargar_config_evaluacion(RAIZ / "config")
    assert config.particion.fraccion_desarrollo == 0.2 and config.repeticiones == 5


# Catálogo y script ------------------------------------------------------------------------
def test_validar_contra_catalogo(sesiones, tienda):
    consultas = [
        cp.Consulta(
            "1", "tienda-prueba", "precio", "x", "", "r", ("JEAN skinny  tiro alto",), None
        ),
        cp.Consulta("2", "tienda-prueba", "precio", "x", "", "r", ("Gorra",), None),
        cp.Consulta("3", "no-existe", "precio", "x", "", "r", ("Polo",), None),
        cp.Consulta("4", "no-existe", "precio", "x", "", "r", (), None),
    ]
    with sesiones() as s:
        assert cp.validar_contra_catalogo(s, consultas) == [
            "2: «Gorra» no está en el catálogo de tienda-prueba.",
            "El negocio «no-existe» no existe en el PMV.",
        ]


def test_script_particionar(tmp_path, monkeypatch, capsys):
    from scripts import corpus as script

    (tmp_path / "f.jpg").write_bytes(b"x")
    filas = [
        fila(str(i), t, ruta_imagen="f.jpg" if t == "imagen" else "")
        for i, t in enumerate(cp.TIPOS * 5)
    ]
    entrada = escribir(tmp_path / "c.csv", filas)
    monkeypatch.setenv("VENDE_CONFIG_DIR", str(RAIZ / "config"))
    monkeypatch.setattr(sys, "argv", ["corpus", "particionar", str(entrada)])
    with pytest.raises(SystemExit) as salida:
        script.main()
    assert salida.value.code == 0
    particionado = tmp_path / "c_particionado.csv"
    consultas = cp.leer_corpus(particionado)
    assert sum(c.particion == "desarrollo" for c in consultas) == 5
    manifiesto = json.loads((tmp_path / "c_particionado.particion.json").read_text("utf-8"))
    assert manifiesto["semilla"] == 20261004
    assert manifiesto["sha256_salida"] == cp.huella_archivo(particionado)
    assert manifiesto["conteos"]["total"] == {"total": 25, "desarrollo": 5, "evaluacion": 20}
    assert "Partición guardada" in capsys.readouterr().out

    # Una segunda ejecución no sobrescribe la partición.
    with pytest.raises(SystemExit) as salida:
        script.main()
    assert salida.value.code == 1
