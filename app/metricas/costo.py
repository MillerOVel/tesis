from dataclasses import dataclass

from app.config import Moneda, PrecioModelo

MILLON = 1_000_000


@dataclass(frozen=True)
class Costo:
    usd: float
    pen: float


def calcular_costo(
    tokens_entrada: int, tokens_salida: int, precio: PrecioModelo, moneda: Moneda
) -> Costo:
    """Costo estimado de una llamada al modelo.

    `tokens_salida` debe incluir los tokens de razonamiento, que el proveedor cobra como salida.
    """
    if tokens_entrada < 0 or tokens_salida < 0:
        raise ValueError("Los tokens no pueden ser negativos")
    usd = (
        tokens_entrada * precio.entrada_usd_por_millon
        + tokens_salida * precio.salida_usd_por_millon
    ) / MILLON
    return Costo(usd=usd, pen=usd * moneda.pen_por_usd)
