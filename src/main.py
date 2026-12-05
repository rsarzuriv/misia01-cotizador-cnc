from cotizador import OrdenCNC

def main():
    orden = OrdenCNC(
        cliente="Mueblería El Alto",
        material="MDF 18mm",
        ancho_m=1.2,
        largo_m=2.4,
        minutos_corte=45
    )
    total = orden.calcular_total()
    print(f"Cliente: {orden.cliente}")
    print(f"Material: {orden.material} | Dimensiones: {orden.ancho_m}m x {orden.largo_m}m")
    print(f"Tiempo CNC: {orden.minutos_corte} min")
    print(f"Cotización total estimada: Bs. {total}")

if __name__ == "__main__":
    main()
    