# Registro de Uso Responsable de Inteligencia Artificial

- **Herramienta utilizada:** Gemini.
- **Qué se solicitó:**
  1. Generación inicial del código PlantUML para el diagrama de clases y el diagrama de secuencia del cotizador CNC.
  2. Propuesta de refactorización del primer componente aplicando los patrones Strategy y Repository en Python.
  3. Apoyo en la identificación de olores de código sobre la primera versión (`src/cotizador.py`).
- **Qué se revisó y corrigió manualmente:**
  1. Se verificó y ajustó la correspondencia exacta de nombres de clases y métodos entre `docs/clases.puml` y los módulos en `src/` (`ServicioCotizacion`, `OrdenCNC`, `TarifaEstandar`, `TarifaMayorista`, `RepositorioMemoria`).
  2. Se agregaron validaciones estrictas de dominio (`ValueError`) en `OrdenCNC` para impedir dimensiones menores o iguales a cero o tiempos de corte negativos.
  3. Se redactó el glosario en palabras propias y se contrastaron los videos del recurso complementario contra las lecturas de la unidad.