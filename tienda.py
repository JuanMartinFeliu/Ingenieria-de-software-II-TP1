from producto import Producto

class Tienda:
    def __init__(self):
        self.inventario = []
        self.carrito = []

    def agregar_producto(self, producto):
        self.inventario.append(producto)

    def buscar_producto(self, nombre):
        for producto in self.inventario:
            if producto.nombre == nombre:
                return producto

        raise ValueError("No se encontró el producto")

    def eliminar_producto(self, nombre):
        for producto in self.inventario:
            if producto.nombre == nombre:
                self.inventario.remove(producto)
                return True

        raise ValueError("El producto que intenta eliminar no existe")

    def aplicar_descuento(self, nombre, descuento): 
        producto = self.buscar_producto(nombre)
        precio_nuevo = producto.precio * (1 - descuento/100)
        producto.actualizar_precio(precio_nuevo)

    def agregar_al_carrito(self, nombre):
        self.buscar_producto(nombre)
        self.carrito.append(nombre)

    def calcular_total_carrito(self, carrito=None):
        if carrito is None:
            carrito = self.carrito

        total = 0
        for nombre in carrito:
            producto = self.buscar_producto(nombre)
            total += producto.precio

        return total
