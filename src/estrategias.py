from abc import ABC, abstractmethod
from orden import OrdenCNC


class EstrategiaCotizacion(ABC):
    @abstractmethod
    def calcular(self, orden: OrdenCNC) -> float:
        pass


class TarifaEstandar(EstrategiaCotizacion):
    COSTO_M2_BASE = 120.0
    COSTO_MINUTO_CNC = 2.5

    def calcular(self, orden: OrdenCNC) -> float:
        subtotal_material = orden.area_m2() * self.COSTO_M2_BASE
        subtotal_maquina = orden.minutos_corte * self.COSTO_MINUTO_CNC
        return round(subtotal_material + subtotal_maquina, 2)


class TarifaMayorista(EstrategiaCotizacion):
    COSTO_M2_BASE = 120.0
    COSTO_MINUTO_CNC = 2.5
    AREA_MINIMA_DESCUENTO = 2.0
    FACTOR_DESCUENTO = 0.85

    def calcular(self, orden: OrdenCNC) -> float:
        base = (orden.area_m2() * self.COSTO_M2_BASE) + (orden.minutos_corte * self.COSTO_MINUTO_CNC)
        if orden.area_m2() >= self.AREA_MINIMA_DESCUENTO:
            return round(base * self.FACTOR_DESCUENTO, 2)
        return round(base, 2)