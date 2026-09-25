# Ingenieria de Software II - Trabajo Práctico N°1

## Puntos 1 y 2 — Configuración inicial y pruebas básicas / Excepciones

### ¿Qué se hizo?

Se implementó la estructura base del sistema de gestión de productos y se escribieron las
primeras pruebas automatizadas usando **pytest**.

- **Punto 1:** se probaron las operaciones básicas del inventario: crear un producto, agregarlo
  a la tienda, buscarlo (caso existente y no existente) y eliminarlo (caso existente y no
  existente).
- **Punto 2:** se modificaron `buscar_producto` y `eliminar_producto` para que lancen una
  excepción cuando el producto no existe, y se agregó el método `actualizar_precio` en
  `Producto`, que lanza una excepción si el nuevo precio es negativo. Se escribieron pruebas
  para verificar que esas excepciones se lanzan correctamente.

### Archivos

| Archivo | Contenido |
|---|---|
| `producto.py` | Clase `Producto` |
| `tienda.py` | Clase `Tienda` |
| `test_producto.py` | Tests de `Producto` |
| `test_tienda.py` | Tests de `Tienda` |

### Cómo correr los tests

Todos los archivos del tipo test deben seguir la nomenclatura: test_nombre_archivo.py para que pytest funcione

Todos los test deben tener seguir esta nomenclatura: test_nombre_del_test() para que pytest funcione

```bash
pip install pytest
pytest
```

### Preguntas conceptuales

**Punto 1 — ¿Puedes identificar pruebas de unidad y de integración en la práctica que se realizó?**

> El test "test_crear_producto" es una prueba unitaria pura, porque testea una sola clase aislada. Los tests de Tienda son pruebas de integración, puesto que Tienda internamente usa objetos Producto.

**Punto 2 — ¿Podría haber escrito las pruebas primero antes de modificar el código de la aplicación? ¿Cómo sería el proceso de escribir primero los tests? Describe el proceso con tus palabras.**

> Sí, se podría haber aplicado TDD (Test-Driven Development): escribir primero el test que espera la excepción (por ejemplo, que eliminar_producto lance ValueError si el producto no existe), verlo fallar porque el código todavía no la lanza, y recién después modificar el método para que la lance y el test pase. Es el ciclo Red-Green-Refactor: primero un test en rojo, después el código mínimo para ponerlo en verde, y por último refactorizar si hace falta.

**Punto 3.1. En lo que va del trabajo práctico, ¿puedes identificar 'Controladores' y 'Resguardos'?**
> - **Controlador (Driver):** Son las funciones de prueba automatizadas (como `test_aplicar_descuento()` en `test_tienda.py`) ejecutadas por `pytest`. Actúan como la capa superior que invoca y estimula a la unidad bajo prueba (`Tienda`).
> - **Resguardo (Stub):** Es el objeto simulado `Mock(spec=Producto)`. Ocupa el lugar de la dependencia hacia la clase `Producto`, respondiendo a las consultas de atributos y métodos (`actualizar_precio`) sin ejecutar la lógica real de esa clase.

**Punto 3.2. ¿Qué es un “test double”? ¿Hay otros nombres para los objetos/funciones simulados?**
> Un **Test Double** (Doble de prueba) es cualquier objeto sustituto que reemplaza a una dependencia real en una prueba de software para aislar la unidad bajo prueba y evitar acoplamientos innecesarios.
> Otros nombres pueden ser: **Dummy, Stub, Spy, Mock** o **Fake**


**Punto 4.1 - Defina usando palabras propias y según la práctica realizada qué es un fixture.**
> Un fixture provee un contexto confiable y consistente para las pruebas. Los fixtures definen los pasos y los datos que componen la fase de preparación de una prueba

**Punto 4.2 - ¿Qué ventajas ve en el uso de fixtures? ¿Qué enfoque de diseño de pruebas estaríamos
aplicando (caja negra/blanca)? **

> Los fixtures tienen las siguientes ventajas:
> - Reutlizacion: Se define el contexto una sola vez
> - Mantenimiento: En caso de que cambie alguna clase solo se debera corregir el fixture 
> - Legibilidad: El fixture se encarga de la preparacion del test por lo que solo queda la parte importante (Act y Assert)

**4.3 - Explique los conceptos de Setup y Teardown en testing.**

> Setup es todo lo que se ejecuta antes del test para dejarlo en un entorno conocido como crear objetos, etc
> Teardown es la fase de limpieza para dejar todo como estaba, cerrar conexiones, borrar archivos, etc.
