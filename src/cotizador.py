class OrdenCNC:
    def __init__(self, cliente, material, ancho_m, largo_m, minutos_corte, costo_m2=120.0, costo_min=2.5):
        self.cliente = cliente
        self.material = material
        self.ancho_m = ancho_m
        self.largo_m = largo_m
        self.minutos_corte = minutos_corte
        self.costo_m2 = costo_m2
        self.costo_min = costo_min

    def calcular_total(self):
        area = self.ancho_m * self.largo_m
        subtotal_material = area * self.costo_m2
        subtotal_maquina = self.minutos_corte * self.costo_min
        return round(subtotal_material + subtotal_maquina, 2)
    