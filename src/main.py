from orden import OrdenCNC
from estrategias import TarifaEstandar, TarifaMayorista
from repositorio import RepositorioMemoria
from servicio import ServicioCotizacion


def main():
    repositorio = RepositorioMemoria()

    orden_unitaria = OrdenCNC("Carpintería Villa Esperanza", "MDF 18mm", 1.2, 1.0, 30)
    servicio_estandar = ServicioCotizacion(TarifaEstandar(), repositorio)
    servicio_estandar.procesar_orden(orden_unitaria)

    orden_mayorista = OrdenCNC("Mueblería El Alto", "Melamina 18mm", 1.2, 2.4, 45)
    servicio_mayorista = ServicioCotizacion(TarifaMayorista(), repositorio)
    servicio_mayorista.procesar_orden(orden_mayorista)

    print("=== ÓRDENES COTIZADAS Y GUARDADAS ===")
    for item in repositorio.listar():
        print(f"- {item['resumen']} -> Total: Bs. {item['total_bs']}")


if __name__ == "__main__":
    main()