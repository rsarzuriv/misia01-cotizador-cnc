# Sistema de Cotización y Control de Órdenes para una Microempresa de Mueblería y Corte CNC

## Problema
En una microempresa de mueblería con router CNC, el cálculo manual de cotizaciones (considerando la variación de tipos de material, espesores, desperdicio de tablero y tiempo de máquina) y el seguimiento informal de pedidos por WhatsApp o cuadernos consumen entre 4 y 6 horas semanales y generan un 15% de errores en presupuestos o retrasos en entrega.

## Modelo de proceso y metodología elegidos
- **Modelo de proceso:** Modelo Ágil (entregas incrementales cortas con retroalimentación continua).
- **Metodología:** Scrum adaptado con tablero Kanban para visualizar y limitar el flujo de trabajo.

## Estructura del proyecto
- `src/cotizador.py`: Lógica de cálculo de cotizaciones según material y tiempo CNC.
- `src/main.py`: Script principal de prueba.
- `.gitignore`: Exclusiones estándar para proyectos Python.