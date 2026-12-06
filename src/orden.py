class OrdenCNC:
    def __init__(self, cliente: str, material: str, ancho_m: float, largo_m: float, minutos_corte: float):
        if ancho_m <= 0 or largo_m <= 0:
            raise ValueError("Las dimensiones del tablero deben ser mayores a cero.")
        if minutos_corte < 0:
            raise ValueError("El tiempo de corte CNC no puede ser negativo.")
        self._cliente = cliente
        self._material = material
        self._ancho_m = ancho_m
        self._largo_m = largo_m
        self._minutos_corte = minutos_corte

    @property
    def cliente(self) -> str:
        return self._cliente

    @property
    def material(self) -> str:
        return self._material

    @property
    def minutos_corte(self) -> float:
        return self._minutos_corte

    def area_m2(self) -> float:
        return round(self._ancho_m * self._largo_m, 2)

    def resumen(self) -> str:
        return f"{self._cliente} | {self._material} ({self._ancho_m}m x {self._largo_m}m) | {self._minutos_corte} min"