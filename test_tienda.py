import pytest
from tienda import Tienda
from producto import Producto

def test_agregar_producto():
    # Arrange (preparo los datos)
    tienda = Tienda()
    p = Producto("Remera", 5000, "Ropa")

    # Act 
    tienda.agregar_producto(p)

    # Assert
    assert p in tienda.inventario

def test_buscar_producto_existente():
    # Arrange
    tienda = Tienda()
    p = Producto("Remera", 5000, "Ropa")

    # Act
    tienda.agregar_producto(p)
    encontrado = tienda.buscar_producto("Remera")

    # Assert
    assert encontrado == p

def test_buscar_producto_no_existente():
    tienda = Tienda()
    with pytest.raises(ValueError):
        tienda.buscar_producto("Pantalon")

def test_elminiar_producto_existente():
    # Arrange
    tienda = Tienda()
    p = Producto("Remera", 5000, "Ropa")
    
    # Act
    tienda.agregar_producto(p)
    borrado = tienda.eliminar_producto("Remera")
    
    # Assert
    assert borrado is True
    assert p not in tienda.inventario

def test_eliminar_producto_no_existente():
    tienda = Tienda()
 
    with pytest.raises(ValueError):
        tienda.eliminar_producto("Pantalon")

def test_actualizar_precio_valido():
    p = Producto("Remera", 5000, "Ropa")

    resultado = p.actualizar_precio(6000)

    assert resultado is True
    assert p.precio == 6000

def test_actualizar_precio_no_valido():
    p = Producto("Remera", 5000, "Ropa")

    with pytest.raises(ValueError):
        p.actualizar_precio(-100)