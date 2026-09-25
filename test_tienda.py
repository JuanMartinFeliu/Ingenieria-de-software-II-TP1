import pytest
from unittest.mock import Mock
from tienda import Tienda
#from test_producto import producto
from producto import Producto

@pytest.fixture
def producto_agregar():
    return Producto("Buzo", 8000, "Ropa")

@pytest.fixture
def producto():
    return Producto("Remera", 5000, "Ropa")

@pytest.fixture
def mock_producto():
    mock = Mock(spec=Producto)
    mock.nombre = "Gorra"
    mock.precio = 500
    mock.categoria = "Ropa"
    return mock

@pytest.fixture
def tienda(producto, mock_producto):
    t = Tienda()
    t.agregar_producto(producto)
    t.agregar_producto(mock_producto)
    t.agregar_producto(Producto("Zapatillas", 12000, "Calzado"))
    return t

def test_agregar_producto(tienda, producto_agregar):
    # Act 
    tienda.agregar_producto(producto_agregar)

    # Assert
    assert producto_agregar in tienda.inventario

def test_buscar_producto_existente(tienda,producto):
    # Act
    encontrado = tienda.buscar_producto("Remera")

    # Assert
    assert encontrado == producto

def test_buscar_producto_no_existente(tienda):
    with pytest.raises(ValueError):
        tienda.buscar_producto("Pantalon")

def test_eliminar_producto_existente(tienda,producto):
    # Act
    borrado = tienda.eliminar_producto("Remera")
    
    # Assert
    assert borrado is True
    assert producto not in tienda.inventario

def test_eliminar_producto_no_existente(tienda):
    with pytest.raises(ValueError):
        tienda.eliminar_producto("Pantalon")

def test_aplicar_descuento(tienda, mock_producto):
    #Act
    tienda.aplicar_descuento("Gorra", 50)

    #Assert
    mock_producto.actualizar_precio.assert_called_once_with(250)

def test_agregar_producto_unitario(tienda,mock_producto):

    #Act 
    tienda.agregar_producto(mock_producto)

    #Assert
    assert mock_producto in tienda.inventario

def test_buscar_producto_existente_unitario(tienda,mock_producto):
    encontrado = tienda.buscar_producto("Gorra")

    #Assert
    assert encontrado == mock_producto

def test_eliminar_producto_existente_unitario(tienda,mock_producto):
    #Act
    borrado = tienda.eliminar_producto("Gorra")
    
    #Assert
    assert borrado is True
    assert mock_producto not in tienda.inventario