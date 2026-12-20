#  Sabores del Ecuador
### Sistema modular de gestión de restaurante en Python

**Estudiante:** Jeremy Peñafiel  
**Asignatura:** Programación Orientada a Objetos  
**Actividad:** Semana 4

## 1. Descripción del proyecto

Sabores del Ecuador es un sistema básico desarrollado en Python que permite organizar la información de un restaurante mediante Programación Orientada a Objetos.

El programa permite registrar productos de la carta, almacenar información de los clientes, consultar los productos disponibles y calcular el valor total de los productos registrados.

## 2. Estructura del proyecto

```text
restaurante_app/
│
├── modelos/
│   ├── producto.py
│   └── cliente.py
│
├── servicios/
│   └── restaurante.py
│
├── main.py
└── README.md
```

## 3. Descripción de los módulos

- **producto.py:** contiene la clase Producto, encargada de representar los platos y bebidas del restaurante.
- **cliente.py:** contiene la clase Cliente, que almacena los datos de las personas registradas.
- **restaurante.py:** administra los productos y clientes mediante diferentes métodos.
- **main.py:** es el archivo principal donde se crean los objetos y se ejecutan las operaciones.
- **README.md:** contiene la documentación del proyecto.

## 4. Tecnologías utilizadas

- Lenguaje de programación Python.
- Visual Studio Code.
- Programación Orientada a Objetos.
- Git y GitHub.

## 5. Ejecución del programa

Para ejecutar el sistema, se debe abrir una terminal en la carpeta principal del proyecto y escribir:

```bash
py main.py
```

## 6. Reflexión personal

Al desarrollar este proyecto comprendí que organizar un programa en diferentes módulos facilita el trabajo y permite mantener el código más ordenado. También aprendí que cada clase debe tener una responsabilidad específica y que las importaciones permiten conectar los distintos archivos.

Esta actividad me ayudó a poner en práctica los constructores, atributos, métodos y objetos, comprendiendo mejor cómo se aplica la Programación Orientada a Objetos en una situación de la vida cotidiana.