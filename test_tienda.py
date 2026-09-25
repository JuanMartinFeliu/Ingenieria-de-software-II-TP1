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

@pytest.fixture
def tienda_con_carrito():
    t = Tienda()
    t.agregar_producto(Producto("Remera", 5000, "Ropa"))
    t.agregar_producto(Producto("Buzo", 8000, "Ropa"))
    t.agregar_producto(Producto("Zapatillas", 12000, "Calzado"))
    return t


def test_calcular_total_carrito_con_descuento(tienda_con_carrito):
    # Act
    tienda_con_carrito.agregar_al_carrito("Zapatillas")
    tienda_con_carrito.agregar_al_carrito("Buzo")
    tienda_con_carrito.aplicar_descuento("Zapatillas", 50)

    # Assert
    assert tienda_con_carrito.calcular_total_carrito() == 14000


@pytest.fixture
def carrito_completo(tienda_con_carrito):
    tienda_con_carrito.agregar_al_carrito("Remera")
    tienda_con_carrito.agregar_al_carrito("Buzo")
    tienda_con_carrito.agregar_al_carrito("Zapatillas")
    return tienda_con_carrito


def test_total_carrito_con_descuento_en_todos_los_productos(carrito_completo):
    # Act
    carrito_completo.aplicar_descuento("Remera", 20)      # 5000 -> 4000
    carrito_completo.aplicar_descuento("Buzo", 25)        # 8000 -> 6000
    carrito_completo.aplicar_descuento("Zapatillas", 10)  # 12000 -> 10800

    # Assert
    assert carrito_completo.calcular_total_carrito() == pytest.approx(20800)

def test_total_carrito_con_descuento_en_producto_repetido(tienda_con_carrito):
    # Act
    tienda_con_carrito.agregar_al_carrito("Remera")
    tienda_con_carrito.agregar_al_carrito("Remera")
    tienda_con_carrito.agregar_al_carrito("Buzo")
    tienda_con_carrito.aplicar_descuento("Remera", 50)    # 5000 -> 2500

    # Assert
    assert tienda_con_carrito.calcular_total_carrito() == pytest.approx(13000)

def test_total_carrito_descuento_antes_de_agregar(tienda_con_carrito):
    # Act
    tienda_con_carrito.aplicar_descuento("Buzo", 50)      # 8000 -> 4000
    tienda_con_carrito.agregar_al_carrito("Buzo")
    tienda_con_carrito.agregar_al_carrito("Remera")

    # Assert
    assert tienda_con_carrito.calcular_total_carrito() == pytest.approx(9000)

def test_total_carrito_con_descuentos_acumulados(carrito_completo):
    # Act
    carrito_completo.aplicar_descuento("Zapatillas", 50)  # 12000 -> 6000
    carrito_completo.aplicar_descuento("Zapatillas", 50)  # 6000 -> 3000

    # Assert
    assert carrito_completo.calcular_total_carrito() == pytest.approx(16000)

@pytest.mark.parametrize("descuento, total_esperado", [
    (0, 25000),
    (10, 23800),
    (50, 19000),
    (100, 13000),
])
def test_total_carrito_segun_porcentaje_de_descuento(carrito_completo, descuento, total_esperado):
    # Act
    carrito_completo.aplicar_descuento("Zapatillas", descuento)

    # Assert
    assert carrito_completo.calcular_total_carrito() == pytest.approx(total_esperado)

def test_calcular_total_carrito_con_lista_explicita(tienda_con_carrito):
    # Arrange
    tienda_con_carrito.agregar_al_carrito("Zapatillas")

    # Act
    total = tienda_con_carrito.calcular_total_carrito(["Remera", "Buzo"])

    # Assert (usa la lista recibida y no el carrito de la tienda)
    assert total == 13000