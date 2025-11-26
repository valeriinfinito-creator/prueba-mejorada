clientes = []


def registrar_cliente():
    nombre = input("Nombre del cliente: ")

    if nombre in clientes:
        print("El cliente ya existe")
        return

    clientes.append(nombre)
    print("Cliente registrado")


def mostrar_clientes():
    if not clientes:
        print("No hay clientes registrados")
        return

    for c in clientes:
        print(f"- {c}")





