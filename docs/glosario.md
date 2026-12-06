# Glosario de Diseño Orientado a Objetos y Código Limpio

## 1. Principios de Diseño
- **Cohesión:** Grado en que los elementos internos de una clase o módulo trabajan juntos hacia un mismo propósito bien definido.
- **Acoplamiento:** Nivel de dependencia entre dos clases; un bajo acoplamiento permite modificar una sin romper la otra.
- **Responsabilidad Única (SRP):** Principio que establece que una clase debe encargarse de una sola tarea y tener un único motivo de cambio.
- **Abierto/Cerrado (OCP):** El software debe permitir agregar nuevas funcionalidades mediante extensión, sin modificar el código ya probado.
- **Sustitución de Liskov (LSP):** Cualquier clase hija debe poder reemplazar a su clase padre sin alterar el comportamiento esperado del sistema.
- **Segregación de Interfaces (ISP):** Es mejor tener interfaces pequeñas y específicas que obligar a una clase a implementar métodos que no usa.
- **Inversión de Dependencias (DIP):** Las clases de alto nivel deben depender de abstracciones (interfaces) y no de implementaciones concretas.

## 2. Patrones de Diseño
- **Strategy:** Encapsula algoritmos o reglas intercambiables en clases separadas para elegir cuál ejecutar en tiempo de ejecución.
- **Observer:** Permite que un objeto notifique automáticamente a varios suscriptores cada vez que cambia su estado.
- **Factory Method:** Delega la creación de objetos a subclases o métodos especializados sin acoplar el código cliente a clases concretas.
- **Adapter:** Convierte la interfaz de una clase existente en otra que el cliente espera, permitiendo que colaboren clases incompatibles.
- **Decorator:** Añade responsabilidades o comportamientos extra a un objeto de forma dinámica envolviéndolo sin usar herencia.
- **Repository:** Separa la lógica de negocio del acceso a datos, simulando una colección en memoria para guardar y consultar entidades.

## 3. Hábitos de Código Limpio
- **Nombres que revelan la intención:** Elegir identificadores claros que expliquen qué guarda una variable o qué hace una función sin necesidad de adivinar.
- **Funciones pequeñas:** Escribir métodos cortos y enfocados en una sola acción concreta para facilitar su lectura y prueba.
- **Manejo claro de errores:** Validar entradas y lanzar excepciones descriptivas en lugar de ocultar fallos o devolver códigos ambiguos.
- **Comentarios que explican el porqué:** Documentar la razón de negocio o decisión técnica detrás de un bloque, no lo que el código ya dice literalmente.
- **Convenciones de nomenclatura:**
  - `camelCase` (`lowerCamelCase`): primera palabra en minúscula y siguientes con inicial mayúscula (ej. `calcularTotal`).
  - `PascalCase` (`UpperCamelCase`): cada palabra inicia con mayúscula, sin guiones (ej. `OrdenCNC`).
  - `snake_case`: todas las letras en minúscula separadas por guion bajo (ej. `calcular_total`).
  - `UPPER_SNAKE_CASE`: todo en mayúsculas con guiones bajos, usado para constantes (ej. `COSTO_MINUTO_CNC`).
  - `kebab-case`: palabras en minúscula separadas por guiones medios, habitual en URLs o archivos (ej. `cotizador-cnc`).

## 4. Programación Orientada a Objetos (POO)
- **POO:** Paradigma que modela el software como un conjunto de objetos que combinan datos y comportamiento, imitando entidades del mundo real.
- **Clase:** Plantilla o molde que define los atributos y métodos comunes que tendrán sus objetos.
- **Atributo:** Variable interna que almacena las características o el estado de un objeto (por ejemplo, ancho, largo o material).
- **Método:** Función definida dentro de una clase que representa una acción u operación que el objeto puede ejecutar.
- **Constructor:** Método especial (`__init__` en Python) que se ejecuta automáticamente al instanciar un objeto para inicializar sus atributos.
- **Destructor:** Método especial (`__del__` en Python) que se ejecuta cuando un objeto es eliminado de memoria para liberar recursos.
- **Objeto (instancia de una clase):** Entidad concreta creada en memoria a partir de una clase, con valores propios en sus atributos.
- **Abstracción:** Proceso de filtrar los detalles complejos de una entidad para quedarse solo con los atributos y métodos esenciales del contexto.
- **Encapsulamiento:** Ocultamiento y protección de los datos internos de un objeto, controlando su acceso mediante métodos o propiedades (`@property`).
- **Herencia:** Mecanismo mediante el cual una subclase adquiere atributos y métodos de una superclase para reutilizar y especializar código.
- **Polimorfismo:** Capacidad de distintos objetos de responder de forma diferente a un mismo mensaje o nombre de método según su clase.

## 5. Aplicación en el Proyecto (`misia01-cotizador-cnc`)
1. **Strategy:** Aparece en `EstrategiaCotizacion` (`TarifaEstandar` y `TarifaMayorista`) para calcular el precio del corte CNC según el tipo de cliente sin llenar `OrdenCNC` de condicionales.
2. **Repository:** Aparece en `OrdenRepository` (`RepositorioMemoria`) para guardar y listar las cotizaciones generadas independientemente de si luego se migran a SQLite o archivos JSON.
3. **Encapsulamiento:** Aparece en `OrdenCNC` al proteger las dimensiones (`_ancho_m`, `_largo_m`) y validar con `@property` que no se registren medidas negativas o iguales a cero.
4. **Destructor (`__del__`) / Observer:** No aparecen en este primer componente porque Python gestiona la memoria automáticamente con su recolector de basura (no manejamos archivos abiertos ni hardware directo aún) y todavía no existe una interfaz gráfica o módulo de notificaciones que deba suscribirse a cambios de estado.

## 6. Convenciones de Nomenclatura en Python (PEP 8)
En nuestro proyecto escrito en **Python**, se aplican las siguientes convenciones oficiales:
- **Clases:** `PascalCase` (ej. `OrdenCNC`, `TarifaEstandar`, `OrdenRepository`).
- **Funciones y métodos:** `snake_case` (ej. `calcular_total()`, `guardar_orden()`).
- **Variables y atributos:** `snake_case` (ej. `ancho_m`, `minutos_corte`, `_costo_m2`).
- **Constantes:** `UPPER_SNAKE_CASE` (ej. `COSTO_BASE_M2`, `TARIFA_MINUTO_CNC`).