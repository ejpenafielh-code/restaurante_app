class Producto:
    # Constructor de la clase Producto
    def __init__(self, nombre, precio, categoria):
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria

    # Método para mostrar la información del producto
    def mostrar_informacion(self):
        return f"Producto: {self.nombre} | Precio: ${self.precio:.2f} | Categoría: {self.categoria}"

    # Representación del objeto como texto
    def __str__(self):
        return self.mostrar_informacion()