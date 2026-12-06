# Sistema de Cotización y Control de Órdenes para una Microempresa de Mueblería y Corte CNC

## Problema
En una microempresa de mueblería con router CNC, el cálculo manual de cotizaciones (considerando la variación de tipos de material, espesores, desperdicio de tablero y tiempo de máquina) y el seguimiento informal de pedidos por WhatsApp o cuadernos consumen entre 4 y 6 horas semanales y generan un 15% de errores en presupuestos o retrasos en entrega.

## Modelo de proceso y metodología elegidos
- **Modelo de proceso:** Modelo Ágil (entregas incrementales cortas con retroalimentación continua).
- **Metodología:** Scrum adaptado con tablero Kanban para visualizar y limitar el flujo de trabajo.

## Estructura del proyecto (Unidad 2 — Diseño Orientado a Objetos)
- `src/orden.py`: Entidad `OrdenCNC` con encapsulamiento y validación de dimensiones y tiempo.
- `src/estrategias.py`: Patrón **Strategy** (`EstrategiaCotizacion`, `TarifaEstandar`, `TarifaMayorista`).
- `src/repositorio.py`: Patrón **Repository** (`OrdenRepository`, `RepositorioMemoria`).
- `src/servicio.py`: Coordinador `ServicioCotizacion` desacoplado mediante abstracciones.
- `src/main.py`: Script principal de demostración.
- `docs/`: Glosario de diseño, análisis de recurso complementario, diagramas UML en PlantUML/PNG, justificación de patrones, revisión de olores y registro de uso de IA.
- `.gitignore`: Exclusiones estándar para proyectos Python.

## Cómo ejecutar el componente
Desde la carpeta raíz del proyecto, ejecutar:
```bash
python src/main.py