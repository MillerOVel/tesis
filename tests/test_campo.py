import pytest

from app.evaluacion.campo import Tarea, escenarios_satisfechos, puntaje_sus, usabilidad, v_aiken


def test_sus_extremos_y_neutro():
    assert puntaje_sus([5, 1] * 5) == 100.0
    assert puntaje_sus([1, 5] * 5) == 0.0
    assert puntaje_sus([3] * 10) == 50.0


def test_sus_ejemplo_de_brooke():
    # Impares 4,5,4,4,4 → 3+4+3+3+3 = 16; pares 2,2,2,2,2 → 3×5 = 15; 2.5 × 31 = 77.5
    assert puntaje_sus([4, 2, 5, 2, 4, 2, 4, 2, 4, 2]) == 77.5


@pytest.mark.parametrize("items", [[4] * 9, [0] + [3] * 9, [6] + [3] * 9])
def test_sus_rechaza_respuestas_invalidas(items):
    with pytest.raises(ValueError):
        puntaje_sus(items)


def test_v_aiken():
    assert v_aiken([4, 4, 4, 4, 4]) == 1.0
    assert v_aiken([1, 1, 1]) == 0.0
    # S = 3+3+2+3+3 = 14; n(c − 1) = 5 × 3 = 15
    assert v_aiken([4, 4, 3, 4, 4]) == pytest.approx(14 / 15)
    with pytest.raises(ValueError):
        v_aiken([5, 4])


def test_usabilidad_d22_a_d25():
    tareas = [
        Tarea("P1", "T1", 1, 0, 2.0),
        Tarea("P1", "T2", 1, 1, 3.0),
        Tarea("P2", "T1", 1, 2, 4.0),
        Tarea("P2", "T2", 0, 1, 6.0),
    ]
    r = usabilidad(tareas, {"P1": [5, 1] * 5, "P2": [3] * 10})
    assert r["d22"] == 75.0
    assert r["d23"] == 2.0  # (1 + 3) / 2
    assert r["d24"] == 5.0  # solo P1 completó todas sus tareas
    assert r["d24_participantes"] == ["P1"]
    assert r["d25"] == 75.0  # (100 + 50) / 2


def test_d42_solo_cuenta_importancia_alta():
    esc = [
        {"importancia": "A", "satisfecho": True},
        {"importancia": "A", "satisfecho": False},
        {"importancia": "M", "satisfecho": False},
    ]
    assert escenarios_satisfechos(esc) == {"altos": 2, "satisfechos": 1, "d42": 50.0}
