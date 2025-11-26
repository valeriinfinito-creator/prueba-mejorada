from libros import libros, consultar_libro

ventas = []


def registrar_venta():
    cliente = input("Nombre del cliente: ")
    titulo = input("Libro vendido: ")

    libro = consultar_libro(titulo)

    if not libro:
        print("El libro no existe")
        return

    cantidad = int(input("Cantidad: "))

    if cantidad > libro["stock"]:
        print("Stock insuficiente")
        return

    descuento = float(input("Descuento (%): "))
    fecha = input("Fecha (DD/MM/AAAA): ")

    total = libro["precio"] * cantidad
    total_desc = total - (total * descuento / 100)

    venta = {
        "cliente": cliente,
        "libro": libro["titulo"],
        "autor": libro["autor"],
        "cantidad": cantidad,
        "fecha": fecha,
        "descuento": descuento,
        "total_bruto": total,
        "total_neto": total_desc
    }

    ventas.append(venta)

    libro["stock"] -= cantidad

    print("Venta registrada")


def mostrar_ventas():
    for v in ventas:
        print(v)


def top_3_vendidos():
    conteo = {}

    for venta in ventas:
        titulo = venta["libro"]
        conteo[titulo] = conteo.get(titulo, 0) + venta["cantidad"]

    top = sorted(conteo.items(), key=lambda x: x[1], reverse=True)[:3]

    print("TOP 3 LIBROS MÁS VENDIDOS")
    for titulo, cantidad in top:
        print(f"{titulo} → {cantidad} ventas")


def reporte_por_autor():
    total_por_autor = {}

    for venta in ventas:
        autor = venta["autor"]
        total_por_autor[autor] = total_por_autor.get(autor, 0) + venta["total_neto"]

    print("REPORTE DE VENTAS POR AUTOR")
    for autor, total in total_por_autor.items():
        print(f"{autor}: ${total}")


def ingresos_totales():
    bruto = sum(v["total_bruto"] for v in ventas)
    neto = sum(v["total_neto"] for v in ventas)

    print(f"\nIngreso bruto total: ${bruto}")
    print(f"Ingreso neto total: ${neto}")
