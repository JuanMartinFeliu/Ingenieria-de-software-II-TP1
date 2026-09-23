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

    encontrado = tienda.buscar_producto("Buzo")

    assert encontrado is None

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

def test_elminiar_producto_existente():
    # Arrange
    tienda = Tienda()
    
    # Act
    borrado = tienda.eliminar_producto("Pantalon")
    
    # Assert
    assert borrado is False