import time
from collections.abc import Callable, Iterator
from contextlib import contextmanager

ETAPAS = ("imagen", "recuperacion", "generacion")


class Cronometro:
    """Mide el tiempo total (recepción → envío) y el de cada etapa, en milisegundos.

    Una etapa que no se ejecuta queda en `None` (por ejemplo, análisis de imagen sin foto).
    """

    def __init__(self, reloj: Callable[[], float] = time.perf_counter) -> None:
        self._reloj = reloj
        self._inicio = reloj()
        self._fin: float | None = None
        self.etapas_ms: dict[str, float | None] = dict.fromkeys(ETAPAS)

    @contextmanager
    def etapa(self, nombre: str) -> Iterator[None]:
        if nombre not in self.etapas_ms:
            raise ValueError(f"Etapa desconocida: {nombre}")
        inicio = self._reloj()
        try:
            yield
        finally:
            self.etapas_ms[nombre] = (self.etapas_ms[nombre] or 0.0) + (
                self._reloj() - inicio
            ) * 1000

    def detener(self) -> float:
        self._fin = self._reloj()
        return self.total_ms

    @property
    def total_ms(self) -> float:
        fin = self._fin if self._fin is not None else self._reloj()
        return (fin - self._inicio) * 1000
