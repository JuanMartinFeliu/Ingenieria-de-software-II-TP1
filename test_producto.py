import pytest
from producto import Producto

def test_crear_producto():
    # Hago el Arrange + Act
    p = Producto("Remera", 5000, "Ropa")

    # Assert (Verifico que el producto se haya guardado bien)

    assert p.nombre == "Remera"
    assert p.precio == 5000
    assert p.categoria == "Ropa"

def test_actualizar_precio_valido():
    p = Producto("Remera", 5000, "Ropa")

    resultado = p.actualizar_precio(6000)

    assert resultado is True
    assert p.precio == 6000

def test_actualizar_precio_no_valido():
    p = Producto("Remera", 5000, "Ropa")

    with pytest.raises(ValueError):
        p.actualizar_precio(-100)