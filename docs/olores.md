# Revisión de Olores de Código y Refactorizaciones

## Olor 1: Números mágicos (Magic Numbers)
- **Commit de refactorización:** `6d117ed`
- **Antes (`src/cotizador.py` v1):**
  ```python
  base = (area * 120.0) + (self.minutos_corte * 2.5)
  total = base * 0.85 if area >= 2.0 else base