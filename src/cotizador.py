class OrdenCNC:
    def __init__(self, cliente, material, ancho_m, largo_m, minutos_corte):
        self.cliente = cliente
        self.material = material
        self.ancho_m = ancho_m
        self.largo_m = largo_m
        self.minutos_corte = minutos_corte

    def calcular_y_guardar(self, tipo_cliente, registros):
        area = self.ancho_m * self.largo_m
        if tipo_cliente == "estandar":
            total = (area * 120.0) + (self.minutos_corte * 2.5)
        elif tipo_cliente == "mayorista":
            base = (area * 120.0) + (self.minutos_corte * 2.5)
            total = base * 0.85 if area >= 2.0 else base
        else:
            total = 0.0
        total = round(total, 2)
        registros.append((self.cliente, total))
        return total