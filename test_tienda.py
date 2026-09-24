import pytest
from unittest.mock import Mock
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

def test_eliminar_producto_existente():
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

def test_aplicar_descuento():
    #Arrange
    tienda = Tienda()
    p = Mock(spec=Producto)
    p.nombre = "Remera"
    p.precio = 5000
    p.categoria = "Ropa"
    tienda.agregar_producto(p)
    
    #Act
    tienda.aplicar_descuento("Remera", 50)

    #Assert
    p.actualizar_precio.assert_called_once_with(2500)

def test_agregar_producto_unitario():
    #Arrange
    tienda = Tienda()
    p = Mock(spec=Producto)
    p.nombre = "Remera"
    p.precio = 5000
    p.categoria = "Ropa"

    #Act 
    tienda.agregar_producto(p)

    #Assert
    assert p in tienda.inventario

def test_buscar_producto_existente_unitario():
    #Arrange
    tienda = Tienda()
    p = Mock(spec=Producto)
    p.nombre = "Remera"
    p.precio = 5000
    p.categoria = "Ropa"
    tienda.agregar_producto(p)
    encontrado = tienda.buscar_producto("Remera")

    #Assert
    assert encontrado == p

def test_eliminar_producto_existente_unitario():
    #Arrange
    tienda = Tienda()
    p = Mock(spec=Producto)
    p.nombre = "Remera"
    p.precio = 5000
    p.categoria = "Ropa"
    
    #Act
    tienda.agregar_producto(p)
    borrado = tienda.eliminar_producto("Remera")
    
    #Assert
    assert borrado is True
    assert p not in tienda.inventario