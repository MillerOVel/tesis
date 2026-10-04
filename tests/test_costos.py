import pytest

from app.evaluacion import costos
from app.evaluacion.corpus import cargar_config_evaluacion
from tests.conftest import RAIZ


def test_horas_y_costo_de_atencion_manual():
    # 48 h/semana × 52/12 semanas = 208 h al mes.
    assert costos.horas_laborables_mes(48) == pytest.approx(208)
    # S/ 1 230 / 208 h = S/ 5.913 por hora; una conversación de 10 min cuesta S/ 0.986.
    assert costos.costo_atencion_manual(1230, 48, 10) == pytest.approx(1230 / 208 / 6)


def test_costo_por_conversacion_con_infraestructura():
    # Servidor de S/ 73 al mes durante 2 h de prueba: S/ 0.20.
    infra = costos.costo_infraestructura(73, 2)
    assert infra == pytest.approx(0.20)
    assert costos.costo_por_conversacion(1.0, infra, 40) == pytest.approx(0.03)
    with pytest.raises(ValueError, match="No hay conversaciones atendidas"):
        costos.costo_por_conversacion(1.0, 0, 0)


def test_demanda_pico_ley_de_little():
    # 12 conversaciones por hora que duran 10 min en promedio: L = 12 × 1/6 h = 2.
    assert costos.demanda_pico(12, 10) == pytest.approx(2.0)


def test_parametros_de_costo_y_carga_del_repositorio():
    config = cargar_config_evaluacion(RAIZ / "config")
    assert config.costos.rmv_pen == 1230 and config.costos.horas_semanales == 48
    carga = config.prueba_carga
    assert carga.umbral_respuesta_s == 10 and carga.niveles == sorted(carga.niveles)
    assert {e.nombre for e in carga.escenarios} == {"solo-texto", "con-imagen", "mixto"}
