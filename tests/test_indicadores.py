import csv
import json
import statistics
import sys

import pytest

from app.evaluacion import indicadores as ind


# Kappa de Cohen ---------------------------------------------------------------------------
def test_kappa_ejemplo_conocido():
    # 50 respuestas: ambos «sí» 20, sí/no 5, no/sí 10, ambos «no» 15.
    # pₒ = 35/50 = 0.70; pₑ = 0.5·0.6 + 0.5·0.4 = 0.50; κ = (0.70 − 0.50)/(1 − 0.50) = 0.40.
    a = [1] * 20 + [1] * 5 + [0] * 10 + [0] * 15
    b = [1] * 20 + [0] * 5 + [1] * 10 + [0] * 15
    assert ind.kappa_cohen(a, b) == pytest.approx(0.40)


def test_kappa_casos_limite():
    assert ind.kappa_cohen([1, 0, 1, 0], [1, 0, 1, 0]) == 1.0
    # Una sola categoría para ambos: acuerdo perfecto (pₑ = 1).
    assert ind.kappa_cohen([1, 1, 1], [1, 1, 1]) == 1.0
    # Desacuerdo total y sistemático: κ = −1.
    assert ind.kappa_cohen([1, 0, 1, 0], [0, 1, 0, 1]) == pytest.approx(-1.0)
    with pytest.raises(ValueError):
        ind.kappa_cohen([1, 0], [1])
    with pytest.raises(ValueError):
        ind.kappa_cohen([], [])


def ind_columnas():
    from app.evaluacion.arnes import COLUMNAS_PLANILLA

    return COLUMNAS_PLANILLA


# Planillas --------------------------------------------------------------------------------
def planilla(ruta, filas):
    """filas: [(ejecucion, tipo, correcta)]"""
    with ruta.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(ind_columnas())
        for ejecucion, tipo, correcta in filas:
            w.writerow([ejecucion, tipo, "¿precio?", "", "S/ 10", "Cuesta S/ 10", correcta, ""])
    return ruta


def test_leer_planilla_valida_cada_fila(tmp_path):
    ruta = planilla(tmp_path / "p.csv", [("P1-1", "precio", "1"), ("I-2-3", "imagen", "0")])
    califs = ind.leer_planilla(ruta)
    assert califs["I-2-3"] == ind.Calificacion("I-2-3", "I-2", 3, "imagen", 0)

    ruta = planilla(tmp_path / "m.csv", [("P1-1", "precio", ""), ("P2", "precio", "1"),
                                         ("P3-1", "precio", "sí")])  # fmt: skip
    with pytest.raises(ind.ErrorPlanilla) as error:
        ind.leer_planilla(ruta)
    texto = "\n".join(error.value.errores)
    assert "línea 2 (P1-1): «correcta» debe ser 1 o 0 (está vacía)" in texto
    assert "ejecución «P2» no válida" in texto and "no «sí»" in texto


def calificaciones(*filas):
    return {e: ind.Calificacion(e, e.rsplit("-", 1)[0], int(e.rsplit("-", 1)[1]), t, c)
            for e, t, c in filas}  # fmt: skip


def test_comparar_y_consolidar():
    e1 = calificaciones(("P1-1", "precio", 1), ("P2-1", "precio", 0), ("I1-1", "imagen", 1))
    e2 = calificaciones(("P1-1", "precio", 1), ("P2-1", "precio", 1), ("I1-1", "imagen", 1))
    acuerdo = ind.comparar(e1, e2)
    assert acuerdo.desacuerdos == ["P2-1"] and acuerdo.acuerdo_observado == pytest.approx(2 / 3)
    with pytest.raises(ind.ErrorPlanilla, match="Faltan 1 desacuerdos"):
        ind.consolidar(e1, e2)
    final = ind.consolidar(e1, e2, calificaciones(("P2-1", "precio", 1)))
    assert {k: v.correcta for k, v in final.items()} == {"P1-1": 1, "P2-1": 1, "I1-1": 1}
    with pytest.raises(ind.ErrorPlanilla, match="mismas ejecuciones"):
        ind.comparar(e1, calificaciones(("P1-1", "precio", 1)))


def test_resolucion_por_repeticion_y_ganancia():
    califs = calificaciones(
        ("P1-1", "precio", 1), ("P2-1", "precio", 0), ("I1-1", "imagen", 1), ("I2-1", "imagen", 1),
        ("P1-2", "precio", 1), ("P2-2", "precio", 1), ("I1-2", "imagen", 0), ("I2-2", "imagen", 1),
    )  # fmt: skip
    d31 = ind.resolucion(califs)
    assert d31["por_repeticion"] == {1: 75.0, 2: 75.0} and d31["de"] == 0.0
    d32 = ind.resolucion(califs, "imagen")
    assert d32["por_repeticion"] == {1: 100.0, 2: 50.0} and d32["media"] == 75.0
    assert d32["de"] == pytest.approx(statistics.stdev([100, 50]))

    sin = {"por_repeticion": {1: 50.0, 2: 50.0}}
    d33 = ind.ganancia_multimodal(d32, sin)
    assert d33["por_repeticion"] == {1: 50.0, 2: 0.0} and d33["media"] == 25.0
    with pytest.raises(ValueError):
        ind.ganancia_multimodal(d32, {"por_repeticion": {9: 1.0}})


# Script -----------------------------------------------------------------------------------
def corrida(carpeta, filas1, filas2):
    carpeta.mkdir()
    planilla(carpeta / "calificacion_evaluador1.csv", filas1)
    planilla(carpeta / "calificacion_evaluador2.csv", filas2)
    return carpeta


def correr_script(monkeypatch, *argumentos):
    from scripts import indicadores

    monkeypatch.setattr(sys, "argv", ["indicadores", *map(str, argumentos)])
    try:
        indicadores.main()
        return 0
    except SystemExit as salida:
        return salida.code


def test_script_pide_consenso_y_calcula(tmp_path, monkeypatch, capsys):
    filas = [("P1-1", "precio", "1"), ("I1-1", "imagen", "1"), ("I2-1", "imagen", "0"),
             ("P1-2", "precio", "1"), ("I1-2", "imagen", "1"), ("I2-2", "imagen", "1")]  # fmt: skip
    distinto = [*filas[:2], ("I2-1", "imagen", "1"), *filas[3:]]
    con = corrida(tmp_path / "con", filas, distinto)

    assert correr_script(monkeypatch, con) == 1
    assert "Hay 1 desacuerdos" in capsys.readouterr().err
    with (con / "desacuerdos.csv").open(encoding="utf-8") as f:
        [fila] = list(csv.DictReader(f))
    assert fila["ejecucion"] == "I2-1" and fila["evaluador1"] == "0" and fila["correcta"] == ""

    planilla(con / "consenso.csv", [("I2-1", "imagen", "0")])
    sin = corrida(tmp_path / "sin", [(e, t, "0") for e, t, _ in filas],
                  [(e, t, "0") for e, t, _ in filas])  # fmt: skip
    assert correr_script(monkeypatch, con, "--sin-vision", sin) == 0
    salida = capsys.readouterr().out
    assert "κ = " in salida and "D3.3" in salida
    resultado = json.loads((con / "indicadores_d3.json").read_text("utf-8"))
    assert resultado["D3.1"]["por_repeticion"] == {"1": pytest.approx(200 / 3), "2": 100.0}
    assert resultado["D3.2"]["por_repeticion"] == {"1": 50.0, "2": 100.0}
    assert resultado["D3.3"]["media"] == 75.0 and resultado["sin_vision"]["kappa"] == 1.0


def test_script_exige_las_mismas_consultas_con_imagen(tmp_path, monkeypatch, capsys):
    con = corrida(tmp_path / "con", [("I1-1", "imagen", "1")], [("I1-1", "imagen", "1")])
    sin = corrida(tmp_path / "sin", [("I9-1", "imagen", "1")], [("I9-1", "imagen", "1")])
    assert correr_script(monkeypatch, con, "--sin-vision", sin) == 1
    assert "mismas consultas con imagen" in capsys.readouterr().err
