from modelos.bebida import Bebida
from modelos.cliente import Cliente
from modelos.producto import Producto
from servicios.restaurante import Restaurante

def mostrar_menu() -> None:
    print()
    print("======================================")
    print("       SISTEMA DE RESTAURANTE")
    print("======================================")
    print("1. Registrar producto")
    print("2. Registrar bebida")
    print("3. Registrar cliente")
    print("--------------------------------------")
    print("4. Listar productos")
    print("5. Listar cliente")
    print("--------------------------------------")
    print("6. Salir")
    
def solicitar_texto(mensaje: str) -> str:
    return input(mensaje).strip()

def solicitar_precio() -> float:
    texto_precio = input("Precio: ").strip()
    try: 
        return float(texto_precio)
    except ValueError as error:
        raise ValueError("El precio debe ser un numero valido.") from error

def registrar_producto(restaurante: Restaurante) -> None:
    print("\nRegistro de producto")
    try:
        producto = Producto(
            codigo=solicitar_texto("Codigo: "),
            nombre=solicitar_texto("Nombre: "),
            categoria=solicitar_texto("Categoria: "),
            precio=solicitar_precio(),
        )
    except ValueError as error:
        print(f"Datos invalidos: {error}")
        return
    
    if restaurante.registrar_producto(producto):
        print("Producto registrado exitosamente.")
    else:
        print("El codigo ya se encuentra registrado.")

def registrar_bebida(restaurante: Restaurante) -> None:
    print("\nRegistro de bebida")
    try:
        bebida = Bebida(
            codigo=solicitar_texto("Codigo: "),
            nombre=solicitar_texto("Nombre: "),
            categoria=solicitar_texto("Categoria: "),
            precio=solicitar_precio(),
            tamaño=solicitar_texto("Tamaño: "),
            tipo_envase=solicitar_texto("Tipo de envase: ")
        )
    except ValueError as error:
        print(f"Datos invalidos: {error}")
        return
    
    if restaurante.registrar_producto(bebida):
        print("Bebida registrada exitosamente.")
    else:
        print("El codigo ya se encuentra registrado.")

def registrar_cliente(restaurante: Restaurante) -> None:
    print("\nRegistro de cliente")
    try:
        cliente = Cliente(
            identificacion=solicitar_texto("Identificacion: "),
            nombre=solicitar_texto("Nombre: "),
            correo=solicitar_texto("Correo: "),
        )
    except ValueError as error:
        print(f"Datos invalidos: {error}")
        return
    
    if restaurante.registrar_cliente(cliente):
        print("Cliente registrado exitosamente.")
    else:
        print("La identificacion ya se encuentra registrada.")


def listar_productos(restaurante: Restaurante) -> None:
    productos = restaurante.listar_productos()
    print("\nProductos registrados")
    if not productos:
        print("No existen productos registrados.")
        return
    for producto in productos:
        print(producto)

def listar_clientes(restaurante: Restaurante) -> None:
    clientes = restaurante.listar_clientes()
    print("\nClientes registrados")
    if not clientes:
        print("No existen clientes registrados.")
        return
    for cliente in clientes:
        print(cliente)

def ejecutar_aplicacion() -> None:
    restaurante = Restaurante()

    while True:
        mostrar_menu()
        opcion = solicitar_texto("Seleccione una opcion:")

        if opcion == "1":
            registrar_producto(restaurante)
        elif opcion == "2":
            registrar_bebida(restaurante)
        elif opcion == "3":
            registrar_cliente(restaurante)
        elif opcion == "4":
            listar_productos(restaurante)
        elif opcion == "5":
            listar_clientes(restaurante)
        elif opcion == "6":
            print("\nGracias por utilizar el sistema Restaurante.")
            break
        else:
            print("\nOpción no válida. Intente nuevamente.")

if __name__ == "__main__":
    ejecutar_aplicacion()