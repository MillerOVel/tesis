import csv
from collections import Counter

from app.evaluacion import juez
from app.evaluacion.arnes import COLUMNAS_PLANILLA

COLUMNAS_EJECUCIONES = ("consulta_id", "negocio", "tipo_consulta", "repeticion", "resultado",
                        "productos_esperados", "respuesta")  # fmt: skip


def escribir(ruta, columnas, filas):
    with ruta.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, columnas)
        w.writeheader()
        w.writerows(filas)


def corrida(carpeta, respuestas):
    """Carpeta del arnés con una repetición: {consulta_id: respuesta}."""
    carpeta.mkdir()
    escribir(carpeta / "ejecuciones.csv", COLUMNAS_EJECUCIONES, [
        {"consulta_id": c, "negocio": "n1", "tipo_consulta": "imagen" if "I" in c else "precio",
         "repeticion": 1, "resultado": "ok", "productos_esperados": "Short",
         "respuesta": r} for c, r in respuestas.items()
    ])  # fmt: skip
    escribir(carpeta / "calificacion_evaluador1.csv", COLUMNAS_PLANILLA, [
        {"ejecucion": f"{c}-1", "tipo_consulta": "precio", "consulta": f"¿{c}?",
         "ruta_imagen": "imagenes/x.jpg" if "I" in c else "", "respuesta_referencia": "S/ 27",
         "respuesta_pmv": r} for c, r in respuestas.items()
    ])  # fmt: skip
    return carpeta


def test_lote_ciego_sin_duplicados_y_reproducible(tmp_path):
    a = corrida(tmp_path / "a", {"N1-T001": "S/ 27", "N1-I001": "Tenemos el short"})
    b = corrida(tmp_path / "b", {"N1-T001": "S/ 27", "N1-I001": "No tenemos"})
    lote, mapa = juez.preparar_lote([a, b], semilla=1, dir_imagenes=tmp_path)
    assert len(lote) == 3  # la respuesta idéntica de N1-T001 se califica una vez
    assert {f["clave"] for f in lote} == set(mapa) == {"J0001", "J0002", "J0003"}
    assert "variante" not in lote[0] and str(a) not in str(lote)
    repetida = next(k for k, v in mapa.items() if len(v) == 2)
    assert sorted(c for c, _ in mapa[repetida]) == [str(a), str(b)]
    assert any(f["ruta_imagen"] == str(tmp_path / "imagenes/x.jpg") for f in lote)
    assert juez.preparar_lote([a, b], semilla=1, dir_imagenes=tmp_path)[0] == lote


def lote_calificado(valores):
    return [{"clave": f"J{i:04d}", "tipo_consulta": "imagen" if i % 4 == 0 else "precio",
             "correcta": str(v), "observacion": "" if v else "E1"}
            for i, v in enumerate(valores, start=1)]  # fmt: skip


def test_muestra_humana_proporcional():
    lote = lote_calificado([1] * 40)  # 10 con imagen, 30 de precio
    elegidas = juez.muestra_humana(lote, 8, semilla=3)
    assert Counter(f["tipo_consulta"] for f in elegidas) == {"precio": 6, "imagen": 2}
    assert elegidas == juez.muestra_humana(lote, 8, semilla=3)


def humanos(valores, claves):
    return [{"clave": c, "correcta": str(v)} for c, v in zip(claves, valores, strict=True)]


def test_validar_pide_consenso_y_luego_mide_al_juez():
    lote = lote_calificado([1, 1, 0, 1, 0, 1, 1, 0])
    claves = [f["clave"] for f in lote]
    e1 = humanos([1, 1, 0, 1, 0, 1, 1, 0], claves)
    e2 = humanos([1, 1, 0, 1, 0, 1, 0, 0], claves)  # discrepa en J0007
    validacion, consenso = juez.validar(lote, e1, e2, None, 0.61)
    assert consenso is None and not validacion.cumple
    assert validacion.humanos.desacuerdos == ["J0007"]
    validacion, consenso = juez.validar(lote, e1, e2, humanos([1], ["J0007"]), 0.61)
    assert validacion.juez.kappa == 1.0 and validacion.cumple
    assert consenso["J0007"].correcta == 1


def test_juez_que_discrepa_no_cumple():
    lote = lote_calificado([0, 0, 1, 0, 1, 0, 0, 1])  # el juez invierte todo
    claves = [f["clave"] for f in lote]
    e = humanos([1, 1, 0, 1, 0, 1, 1, 0], claves)
    validacion, _ = juez.validar(lote, e, e, None, 0.61)
    assert validacion.humanos.kappa == 1.0 and validacion.juez.kappa < 0 and not validacion.cumple


def test_planillas_finales_reparten_y_prefieren_el_consenso(tmp_path):
    a = corrida(tmp_path / "a", {"N1-T001": "S/ 27", "N1-I001": "Tenemos el short"})
    b = corrida(tmp_path / "b", {"N1-T001": "S/ 27", "N1-I001": "No tenemos"})
    lote, mapa = juez.preparar_lote([a, b], semilla=1)
    for f in lote:
        f["correcta"], f["observacion"] = ("0", "E5") if f["respuesta_pmv"] == "No tenemos" else (
            "1", "")  # fmt: skip
    repetida = next(k for k, v in mapa.items() if len(v) == 2)
    consenso = juez._calificaciones([{"clave": repetida, "correcta": "0"}], "consenso")
    finales = juez.planillas_finales(lote, mapa, consenso)
    por = {c: {f["ejecucion"]: (f["correcta"], f["observacion"]) for f in filas}
           for c, filas in finales.items()}  # fmt: skip
    assert por[str(a)] == {"N1-T001-1": ("0", ""), "N1-I001-1": ("1", "")}
    assert por[str(b)] == {"N1-T001-1": ("0", ""), "N1-I001-1": ("0", "E5")}


def test_indicadores_usan_la_planilla_del_juez(tmp_path):
    import json

    from scripts.indicadores import evaluar_carpeta

    carpeta = corrida(tmp_path / "a", {"N1-T001": "S/ 27", "N1-I001": "Tenemos el short"})
    escribir(carpeta / "calificacion_juez_ia.csv", COLUMNAS_PLANILLA, [
        {"ejecucion": "N1-T001-1", "tipo_consulta": "precio", "correcta": "1"},
        {"ejecucion": "N1-I001-1", "tipo_consulta": "imagen", "correcta": "0"},
    ])  # fmt: skip
    validacion = {"cumple": True, "humanos": {"kappa": 0.8, "acuerdo_observado": 0.9,
                                              "elementos": 100, "desacuerdos": []}}  # fmt: skip
    (carpeta / "validacion_juez.json").write_text(json.dumps(validacion), "utf-8")
    acuerdo, califs = evaluar_carpeta(carpeta)
    assert acuerdo.kappa == 0.8 and acuerdo.elementos == 100
    assert {k: c.correcta for k, c in califs.items()} == {"N1-T001-1": 1, "N1-I001-1": 0}


def test_validar_con_un_solo_evaluador_humano():
    lote = lote_calificado([1, 1, 0, 1, 0, 1, 1, 0])
    claves = [f["clave"] for f in lote]
    e1 = humanos([1, 1, 0, 1, 0, 1, 0, 0], claves)  # discrepa del juez en J0007
    validacion, referencia = juez.validar(lote, e1, None, None, 0.61)
    assert validacion.humanos is None and validacion.juez.desacuerdos == ["J0007"]
    assert validacion.cumple and validacion.como_dict()["evaluadores_humanos"] == 1
    assert referencia["J0007"].correcta == 0  # en la muestra prevalece el humano
    validacion, _ = juez.validar(lote, e1, None, None, 0.9)
    assert not validacion.cumple


def test_planillas_sin_muestra_exigen_el_lote_completo(tmp_path):
    import pytest

    from app.evaluacion import indicadores as ind

    a = corrida(tmp_path / "a", {"N1-T001": "S/ 27", "N1-I001": "No tenemos"})
    lote, mapa = juez.preparar_lote([a], semilla=1)
    with pytest.raises(ind.ErrorPlanilla):
        juez.planillas_sin_muestra(lote, mapa)
    for f in lote:
        f["correcta"], f["observacion"] = ("0", "E5") if f["respuesta_pmv"] == "No tenemos" else (
            "1", "")  # fmt: skip
    filas = juez.planillas_sin_muestra(lote, mapa)[str(a)]
    assert {f["ejecucion"]: (f["correcta"], f["observacion"]) for f in filas} == {
        "N1-T001-1": ("1", ""),
        "N1-I001-1": ("0", "E5"),
    }
