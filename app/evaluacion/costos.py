"""Costo por conversación (D1.5) y demanda pico (criterio de D1.4).

- D1.5 = C / N; C = costo de infraestructura y de uso de modelos registrado en las pruebas;
  N = conversaciones atendidas (Vu et al., 2026).
- Criterio de D1.5: menor que el costo de atención manual = (RMV ÷ horas mensuales con jornada
  de 48 h/semana) × tiempo de atención por conversación (M1).
- Criterio de D1.4: capacidad ≥ demanda pico L = λ · W (Little, 1961); λ = conversaciones que
  llegan por hora en la hora pico; W = duración media de una conversación.
"""

SEMANAS_POR_MES = 52 / 12  # 4.33 semanas
HORAS_POR_MES_CALENDARIO = 365 * 24 / 12  # 730 h, para prorratear un costo mensual


def horas_laborables_mes(horas_semanales: float) -> float:
    """Horas trabajadas en un mes con la jornada semanal dada (48 h → 208 h)."""
    return horas_semanales * SEMANAS_POR_MES


def costo_atencion_manual(rmv_pen: float, horas_semanales: float, minutos: float) -> float:
    """Costo en soles de atender a mano una conversación de `minutos` de duración."""
    return rmv_pen / horas_laborables_mes(horas_semanales) * minutos / 60


def costo_infraestructura(costo_mensual_pen: float, horas_de_prueba: float) -> float:
    """Parte del costo mensual del servidor que corresponde a la duración de la prueba."""
    return costo_mensual_pen / HORAS_POR_MES_CALENDARIO * horas_de_prueba


def costo_por_conversacion(
    costo_modelos_pen: float, costo_infra_pen: float, atendidas: int
) -> float:
    if atendidas <= 0:
        raise ValueError("No hay conversaciones atendidas: el costo por conversación no se define.")
    return (costo_modelos_pen + costo_infra_pen) / atendidas


def demanda_pico(llegadas_por_hora: float, duracion_media_min: float) -> float:
    """L = λ · W: conversaciones simultáneas promedio en la hora pico."""
    return llegadas_por_hora * duracion_media_min / 60
