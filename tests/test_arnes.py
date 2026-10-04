import csv
import json
import statistics
import sys

import pytest
from sqlalchemy import select

from app.evaluacion import arnes
from app.evaluacion.corpus import Consulta
from app.motor.falso import ProveedorFalso
from app.motor.servicio import MotorConversacional
from app.vision.analizador import AnalizadorLLM
from app.vision.servicio import ComponenteVision
from tests.test_web import PNG


@pytest.fixture
def motor(config, sesiones, recuperador, codificador_imagen):
    proveedor = ProveedorFalso()
    return MotorConversacional(
        config,
        proveedor,
        sesiones,
        recuperador,
        ComponenteVision(config.vision, AnalizadorLLM(config, proveedor), codificador_imagen),
    )


def consulta(id_, tipo="precio", productos=(), texto="¿precio del jean?", imagen=None):
    return Consulta(id_, "tienda-prueba", tipo, texto, imagen.name if imagen else "", "ref",
                    tuple(productos), "desarrollo", imagen)  # fmt: skip


# Variantes de configuración ---------------------------------------------------------------
def test_aplicar_variante_valida_y_cambia_la_huella(config):
    sin_cambios = arnes.aplicar_variante(config, {})
    assert sin_cambios.huella == config.huella
    clip = arnes.aplicar_variante(config, {"vision": {"estrategia": "clip"}})
    assert clip.vision.estrategia == "clip" and clip.vision.rrf_k == config.vision.rrf_k
    assert clip.huella != config.huella and config.vision.estrategia == "fusion"
    otra = arnes.aplicar_variante(config, {"vision": {"estrategia": "clip", "rrf_k": 30}})
    assert otra.huella not in (clip.huella, config.huella)
    # Misma variante, misma huella.
    assert arnes.aplicar_variante(config, {"vision": {"estrategia": "clip"}}).huella == clip.huella


@pytest.mark.parametrize(
    ("cambios", "mensaje"),
    [
        ({"precios": {}}, "no variable"),
        ({"vision": {"estrategia": "magia"}}, "estrategia"),
        ({"vision": {"inventado": 1}}, "desconocidos"),
        ({"agente": {"prompt_sistema": "otro.md"}}, "prompts"),
        ({"generacion": {"modelo": "sin-precio"}}, "No hay precio"),
    ],
)
def test_aplicar_variante_rechaza(config, cambios, mensaje):
    with pytest.raises((arnes.ErrorVariante, ValueError), match=mensaje):
        arnes.aplicar_variante(config, cambios)


# Ejecución --------------------------------------------------------------------------------
def test_ejecuta_repeticiones_en_conversaciones_nuevas(motor, sesiones, tienda, tmp_path):
    foto = tmp_path / "f.png"
    foto.write_bytes(PNG + b"\x01" * 100)
    consultas = [
        consulta("P1", productos=["Jean skinny tiro alto"]),
        consulta("P2", productos=["Producto que no existe"]),
        consulta("R1", "recomendacion", productos=[]),
        consulta("I1", "imagen", productos=["polo básico cuello redondo"], texto="", imagen=foto),
    ]
    avances = []
    ejecuciones = arnes.ejecutar(
        motor, sesiones, consultas, 2, lambda i, total, e: avances.append((i, total))
    )
    assert len(ejecuciones) == 8 and avances[-1] == (8, 8)
    assert [e.repeticion for e in ejecuciones] == [1] * 4 + [2] * 4
    assert len({e.conversacion_id for e in ejecuciones}) == 8
    por_id = {e.consulta.id: e for e in ejecuciones if e.repeticion == 1}
    assert por_id["P1"].acierto_recuperacion is True
    assert por_id["P2"].acierto_recuperacion is False
    assert por_id["R1"].acierto_recuperacion is None
    assert por_id["I1"].acierto_recuperacion is True and por_id["I1"].t_imagen_ms is not None
    assert "Jean skinny tiro alto" in por_id["P1"].productos_recuperados
    assert all(e.resultado == "ok" and e.costo_pen > 0 for e in ejecuciones)

    from app.datos.modelos import RegistroRespuesta

    with sesiones() as s:
        assert set(s.scalars(select(RegistroRespuesta.canal))) == {"evaluacion"}


def test_imagen_invalida_queda_como_error(motor, sesiones, tienda, tmp_path):
    foto = tmp_path / "f.gif"
    foto.write_bytes(b"GIF89a")
    [e] = arnes.ejecutar(motor, sesiones, [consulta("I1", "imagen", imagen=foto)], 1)
    assert e.resultado == "error" and "JPG, PNG o WEBP" in e.detalle_error


def test_negocio_inexistente(motor, sesiones):
    with pytest.raises(LookupError, match="no existe"):
        arnes.ejecutar(motor, sesiones, [consulta("P1")], 1)


# Resumen ----------------------------------------------------------------------------------
def ejecucion(id_, tipo, rep, ms, costo, acierto, resultado="ok"):
    return arnes.Ejecucion(consulta(id_, tipo), rep, "c", "r", resultado, t_total_ms=ms,
                           costo_pen=costo, acierto_recuperacion=acierto)  # fmt: skip


def test_resumen_con_media_desviacion_minimo_y_maximo():
    ejecuciones = [
        ejecucion("P1", "precio", 1, 1000, 0.002, True),
        ejecucion("P2", "precio", 1, 3000, 0.004, False),
        ejecucion("I1", "imagen", 1, 5000, 0.006, True),
        ejecucion("P1", "precio", 2, 2000, 0.002, True),
        ejecucion("P2", "precio", 2, 4000, 0.004, True),
        ejecucion("I1", "imagen", 2, 9000, 0.0, None, resultado="error"),
    ]
    r = arnes.resumir(ejecuciones)
    assert set(r) == {"precio", "imagen", "total"}
    total = r["total"]
    assert (total["consultas"], total["ejecuciones"], total["errores"]) == (3, 6, 1)
    # Tiempos y costos solo de las respuestas correctas (sin la que falló).
    tiempos = [1, 3, 5, 2, 4]
    assert total["tiempo_s"] == {"media": 3.0, "de": statistics.stdev(tiempos), "min": 1,
                                 "max": 5}  # fmt: skip
    assert total["costo_pen"]["max"] == 0.006
    # Acierto por repetición: r1 = 2/3, r2 = 2/2 (la ejecución con error no espera productos).
    acierto = total["acierto_recuperacion_pct"]
    assert acierto["por_repeticion"] == {1: pytest.approx(66.667, 0.001), 2: 100.0}
    assert acierto["media"] == pytest.approx(83.333, 0.001)
    assert acierto["de"] == pytest.approx(statistics.stdev([200 / 3, 100]))
    assert r["precio"]["acierto_recuperacion_pct"]["por_repeticion"] == {1: 50.0, 2: 100.0}
    assert r["imagen"]["acierto_recuperacion_pct"]["de"] == 0.0


def test_exporta_ejecuciones_y_planilla(tmp_path):
    ejecuciones = [ejecucion("P1", "precio", 1, 1500, 0.003, True)]
    ejecuciones[0].productos_recuperados = ["Polo", "Jean"]
    arnes.exportar_ejecuciones(ejecuciones, tmp_path / "e.csv")
    arnes.exportar_planilla(ejecuciones, tmp_path / "p.csv")
    with (tmp_path / "e.csv").open(encoding="utf-8") as f:
        [fila] = list(csv.DictReader(f))
    assert fila["consulta_id"] == "P1" and fila["productos_recuperados"] == "Polo;Jean"
    assert fila["acierto_recuperacion"] == "1" and fila["t_total_ms"] == "1500"
    with (tmp_path / "p.csv").open(encoding="utf-8") as f:
        [fila] = list(csv.DictReader(f))
    assert fila["ejecucion"] == "P1-1" and fila["respuesta_referencia"] == "ref"
    assert fila["correcta"] == "" and tuple(fila) == arnes.COLUMNAS_PLANILLA


# Script -----------------------------------------------------------------------------------
def test_script_protege_la_evaluacion_final(tmp_path, monkeypatch, capsys):
    from scripts import evaluar
    from tests.test_corpus import escribir, fila

    corpus = escribir(tmp_path / "c.csv", [fila("1", particion="evaluacion")])

    def correr(*opciones):
        monkeypatch.setattr(sys, "argv", ["evaluar", str(corpus), *opciones])
        with pytest.raises(SystemExit) as salida:
            evaluar.main()
        return str(salida.value.code)

    salida = str(tmp_path / "res")
    assert "una sola vez" in correr("--particion", "evaluacion", "--salida", salida)
    assert "una sola vez" in correr(
        "--particion", "evaluacion", "--evaluacion-final", "--variantes", "x.yaml"
    )
    assert "No hay consultas de desarrollo" in correr("--salida", salida)
    marca = evaluar.marca_evaluacion_final(tmp_path / "res", corpus, sin_vision=False)
    marca.parent.mkdir()
    marca.write_text(json.dumps({}))
    assert "ya se ejecutó" in correr(
        "--particion", "evaluacion", "--evaluacion-final", "--salida", salida
    )


def test_variantes_del_repositorio_son_validas(config):
    from pathlib import Path

    from scripts.evaluar import leer_variantes

    ruta = Path(__file__).resolve().parent.parent / "config" / "variantes_seleccion.yaml"
    variantes = leer_variantes(ruta, None)
    assert variantes[0] == {"nombre": "flash-lite-fusion", "cambios": {}}
    for v in variantes:
        # Cada variante se puede aplicar (parámetros válidos y modelo con precio).
        arnes.aplicar_variante(config, v["cambios"])
    assert [v["nombre"] for v in leer_variantes(ruta, ["gpt-4o-fusion"])] == ["gpt-4o-fusion"]
    with pytest.raises(SystemExit, match="desconocidas"):
        leer_variantes(ruta, ["no-existe"])
