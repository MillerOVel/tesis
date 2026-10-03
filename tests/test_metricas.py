from datetime import date

import pytest

from app.config import Moneda, PrecioModelo
from app.metricas import Cronometro, calcular_costo

PRECIO = PrecioModelo(
    entrada_usd_por_millon=0.30, salida_usd_por_millon=2.50, fecha=date(2026, 10, 3), fuente="t"
)
MONEDA = Moneda(pen_por_usd=3.5, fecha=date(2026, 10, 3), fuente="t")


def test_costo_por_millon_de_tokens():
    c = calcular_costo(1_000_000, 1_000_000, PRECIO, MONEDA)
    assert c.usd == pytest.approx(2.80)
    assert c.pen == pytest.approx(9.80)


def test_costo_de_una_respuesta_corta():
    # 200 tokens de entrada y 50 de salida: (200·0.30 + 50·2.50) / 1e6 = 0.000185 USD
    c = calcular_costo(200, 50, PRECIO, MONEDA)
    assert c.usd == pytest.approx(0.000185)
    assert c.pen == pytest.approx(0.000185 * 3.5)


def test_costo_cero_sin_tokens():
    assert calcular_costo(0, 0, PRECIO, MONEDA).usd == 0


def test_costo_rechaza_tokens_negativos():
    with pytest.raises(ValueError):
        calcular_costo(-1, 0, PRECIO, MONEDA)


class RelojFalso:
    def __init__(self):
        self.t = 0.0

    def __call__(self):
        return self.t


def test_cronometro_mide_total_y_etapas():
    reloj = RelojFalso()
    crono = Cronometro(reloj)
    reloj.t = 0.1
    with crono.etapa("recuperacion"):
        reloj.t = 0.3
    with crono.etapa("generacion"):
        reloj.t = 1.3
    reloj.t = 1.4
    crono.detener()
    reloj.t = 9.0  # después de detener no cambia
    assert crono.total_ms == pytest.approx(1400)
    assert crono.etapas_ms["recuperacion"] == pytest.approx(200)
    assert crono.etapas_ms["generacion"] == pytest.approx(1000)
    assert crono.etapas_ms["imagen"] is None


def test_cronometro_registra_etapa_aunque_falle():
    reloj = RelojFalso()
    crono = Cronometro(reloj)
    with pytest.raises(RuntimeError), crono.etapa("generacion"):
        reloj.t = 0.5
        raise RuntimeError("falla")
    assert crono.etapas_ms["generacion"] == pytest.approx(500)


def test_cronometro_rechaza_etapa_desconocida():
    with pytest.raises(ValueError), Cronometro().etapa("otra"):
        pass
