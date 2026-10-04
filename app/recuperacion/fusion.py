"""Fusión de rankings con Reciprocal Rank Fusion (Cormack, Clarke y Büttcher, 2009).

puntaje(d) = Σ_r 1 / (k + posición_r(d)), con posiciones desde 1. No requiere que los
puntajes de las rutas (coseno E5, coseno CLIP) estén en la misma escala.
"""

from app.recuperacion.base import Recuperado


def fusionar_rrf(rankings: list[list[Recuperado]], k: int) -> list[Recuperado]:
    """Combina rankings de productos. Empates: gana el que aparece primero en alguna ruta
    y, después, el id menor (resultado determinista)."""
    puntajes: dict[int, float] = {}
    mejor_posicion: dict[int, int] = {}
    for ranking in rankings:
        for posicion, r in enumerate(ranking, start=1):
            puntajes[r.ref_id] = puntajes.get(r.ref_id, 0.0) + 1.0 / (k + posicion)
            mejor_posicion[r.ref_id] = min(mejor_posicion.get(r.ref_id, posicion), posicion)
    orden = sorted(puntajes, key=lambda i: (-puntajes[i], mejor_posicion[i], i))
    return [Recuperado("producto", i, puntajes[i]) for i in orden]
