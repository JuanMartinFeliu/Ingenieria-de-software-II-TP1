# Ingenieria-de-software-II-TP1
Trabajo práctico n°1 de Ingeniería de Software ll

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

**Punto 1 — ¿Puedes identificar pruebas de unidad y de integración en la práctica que se
realizó?**

> [Respuesta acá]

**Punto 2 — ¿Podría haber escrito las pruebas primero antes de modificar el código de la
aplicación? ¿Cómo sería el proceso de escribir primero los tests? Describe el proceso con tus
palabras.**

> [Respuesta acá]