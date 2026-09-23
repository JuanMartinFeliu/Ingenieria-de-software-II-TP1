from producto import Producto

def test_crear_producto():
    # Hago el Arrange + Act
    p = Producto("Remera", 5000, "Ropa")

    # Assert (Verifico que el producto se haya guardado bien)

    assert p.nombre == "Remera"
    assert p.precio == 5000
    assert p.categoria == "Ropa"