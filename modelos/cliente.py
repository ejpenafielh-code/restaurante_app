class Cliente:
    # Constructor para registrar los datos del cliente
    def __init__(self, nombre, telefono, codigo_cliente):
        self.nombre = nombre
        self.telefono = telefono
        self.codigo_cliente = codigo_cliente

    # Método para actualizar el teléfono del cliente
    def actualizar_telefono(self, nuevo_telefono):
        self.telefono = nuevo_telefono
        return "Teléfono actualizado correctamente."

    # Método para mostrar los datos del cliente
    def __str__(self):
        return (
            f"Cliente: {self.nombre} | "
            f"Código: {self.codigo_cliente} | "
            f"Teléfono: {self.telefono}"
        )
