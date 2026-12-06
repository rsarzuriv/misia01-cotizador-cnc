from orden import OrdenCNC
from estrategias import EstrategiaCotizacion
from repositorio import OrdenRepository


class ServicioCotizacion:
    def __init__(self, estrategia: EstrategiaCotizacion, repositorio: OrdenRepository):
        self._estrategia = estrategia
        self._repositorio = repositorio

    def procesar_orden(self, orden: OrdenCNC) -> float:
        total = self._estrategia.calcular(orden)
        self._repositorio.guardar(orden, total)
        return total