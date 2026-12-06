# Recurso Complementario — Análisis de Videos (@jhondotdev)

> **Nota:** El canal de TikTok se empleó únicamente como recurso audiovisual de apoyo para reforzar conceptos; cada punto fue contrastado contra la bibliografía de la unidad (*Fundamentos de POO en Python*) y no se cita como fuente bibliográfica formal.

## Video 1: Patrón de comportamiento — Strategy
- **Enlace específico:** https://vt.tiktok.com/ZSs7NBVQC/
- **Qué explica:** Presenta el patrón Strategy como una forma de encapsular distintos algoritmos o reglas de negocio en clases intercambiables para evitar bloques condicionales largos (`if/elif`) dentro de una misma clase.
- **Idea útil que me llevo:** Separar las reglas de cobro del taller CNC en clases concretas (`TarifaEstandar` y `TarifaMayorista`) que implementan una interfaz común (`EstrategiaCotizacion`), permitiendo sumar nuevas tarifas sin editar el código ya probado.
- **Matiz o contraste con las lecturas:** Por la brevedad del formato, el video no detalla el mecanismo interno que hace posible el intercambio de estrategias. Al contrastarlo con las lecturas de POO en Python de la unidad, se comprueba que el patrón se apoya directamente en el polimorfismo (sobrescritura de métodos) y en la abstracción mediante clases base.

## Video 2: Principio de Inversión de Dependencias (D de SOLID)
- **Enlace específico:** https://vt.tiktok.com/ZSs7NxJtQ/
- **Qué explica:** Explica que los módulos de alto nivel no deben depender de implementaciones concretas (detalles), sino de abstracciones o "acuerdos" compartidos, reduciendo el acoplamiento del sistema.
- **Idea útil que me llevo:** Inyectar `EstrategiaCotizacion` y `OrdenRepository` en `ServicioCotizacion` para que el servicio no sepa si las órdenes se guardan en memoria (`RepositorioMemoria`) o en una base de datos SQLite futura.
- **Matiz o contraste con las lecturas:** El video da una intuición clara ("acuerdos, no detalles"), pero en Python no existen interfaces estrictas como en Java o C#. Revisando las lecturas de la unidad y las convenciones de Python, se confirma que este principio se materializa definiendo clases abstractas (`ABC` y `@abstractmethod`) y modelando las dependencias en el diagrama de clases UML.

## Video 3: Principio de Responsabilidad Única (S de SOLID)
- **Enlace específico:** https://vt.tiktok.com/ZSs7Na448/
- **Qué explica:** Muestra el problema de las clases que "hacen de todo" (por ejemplo, una clase `Pedido` que calcula, guarda, envía correos y genera reportes), explicando que cada clase debe tener una única responsabilidad y un solo motivo de cambio.
- **Idea útil que me llevo:** Identificar y corregir el olor de código de nuestra primera versión (`src/cotizador.py`), donde `OrdenCNC` calculaba precios con `if/elif` y además guardaba registros en una lista; al refactorizar, `OrdenCNC` quedó enfocada únicamente en los datos y validaciones de la orden.
- **Matiz o contraste con las lecturas:** En un video corto puede dar la impresión de que cualquier método extra obliga a crear una clase nueva. Contrastándolo con las lecturas de diseño orientado a objetos, el criterio correcto es la cohesión y el encapsulamiento: agrupar en una misma clase los atributos y métodos que pertenecen a la misma entidad y cambian por la misma razón de negocio.