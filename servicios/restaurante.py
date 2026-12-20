
class Restaurante:
    # Datos principales del restaurante
    def __init__(self, nombre, especialidad):
        self.nombre = nombre
        self.especialidad = especialidad
        self.productos = []
        self.clientes = []

    # Incorporar productos a la carta
    def agregar_producto(self, producto):
        self.productos.append(producto)
        print(f"Producto agregado: {producto.nombre}")

    # Registrar clientes
    def registrar_cliente(self, cliente):
        self.clientes.append(cliente)
        print(f"Cliente registrado: {cliente.nombre}")

    # Consultar los productos disponibles
    def mostrar_carta(self):
        print(f"\nCARTA DE {self.nombre.upper()}")
        print("-" * 40)
        for producto in self.productos:
            print(producto)

    # Consultar los clientes registrados
    def mostrar_clientes(self):
        print("\nCLIENTES REGISTRADOS")
        print("-" * 40)
        for cliente in self.clientes:
            print(cliente)

    # Obtener el valor acumulado de la carta
    def valor_total_carta(self):
        return sum(producto.precio for producto in self.productos)

    def __str__(self):
        return f"{self.nombre} - Especialidad: {self.especialidad}"

    # Mostrar los clientes registrados
    def mostrar_clientes(self):
        print("\n--- CLIENTES REGISTRADOS ---")
        for cliente in self.clientes:
            print(cliente)

    # Calcular el valor total de los productos
    def calcular_valor_carta(self):
        total = sum(producto.precio for producto in self.productos)
        return total
