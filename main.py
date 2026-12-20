
# Importamos las clases de nuestro proyecto
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


# Creamos nuestro restaurante
mi_restaurante = Restaurante(
    "Sabores del Ecuador",
    "Comida tradicional ecuatoriana"
)

# Registramos los productos de nuestra carta
producto1 = Producto("Encebollado", 3.50, "Plato principal")
producto2 = Producto("Seco de gallina", 4.00, "Plato principal")
producto3 = Producto("Jugo de lima", 1.50, "Bebida")

mi_restaurante.agregar_producto(producto1)
mi_restaurante.agregar_producto(producto2)
mi_restaurante.agregar_producto(producto3)

# Registramos clientes
cliente1 = Cliente("Juan Pérez", "0991248976", "CL001")
cliente2 = Cliente("Andrea Torres", "0956789321", "CL002")

mi_restaurante.registrar_cliente(cliente1)
mi_restaurante.registrar_cliente(cliente2)

# Mostramos la información del restaurante
print("\n================================")
print("BIENVENIDOS A NUESTRO RESTAURANTE")
print("================================")
print(mi_restaurante)

mi_restaurante.mostrar_carta()
mi_restaurante.mostrar_clientes()

# Mostramos el valor total de la carta
print("\nValor total de los productos: $",
      mi_restaurante.valor_total_carta())


