from libros import (
    libros,
    mostrar_libros,
    registrar_libro,
    consultar_libro,
    actualizar,
    eliminar
)

from clientes import (
    registrar_cliente,
    mostrar_clientes
)

from ventas import (
    registrar_venta,
    mostrar_ventas,
    top_3_vendidos,
    reporte_por_autor,
    ingresos_totales
)

def menu():
    while True:
        print("MENÚ PRINCIPAL")
        print("1. Registrar libro")
        print("2. Consultar libro")
        print("3. Actualizar libro")
        print("4. Eliminar libro")
        print("5. Registrar cliente")
        print("6. Registrar venta")
        print("7. Mostrar ventas")
        print("8. Top 3 libros más vendidos")
        print("9. Reporte de ventas por autor")
        print("10. Ingresos netos y brutos")
        print("11. Mostrar clientes")
        print("12. Mostrar libros")
        print("0. Salir")

        opcion = input("Elige una opción: ")

        if opcion == "1":
            titulo = input("Título: ")
            categoria = input("Categoría: ")
            autor = input("Autor: ")
            precio = float(input("Precio: "))
            stock = int(input("Stock: "))
            registrar_libro(titulo, categoria, autor, precio, stock)

        elif opcion == "2":
            titulo = input("Título del libro: ")
            libro = consultar_libro(titulo)
            print(libro if libro else "No encontrado")

        elif opcion == "3":
            titulo = input("Título a actualizar: ")
            nueva_categoria = input("Nueva categoría: ")
            nuevo_autor = input("Nuevo autor: ")
            nuevo_precio = input("Nuevo precio: ")
            nuevo_stock = input("Nuevo stock: ")

            actualizar(
                titulo,
                nueva_categoria or None,
                nuevo_autor or None,
                float(nuevo_precio) if nuevo_precio else None,
                int(nuevo_stock) if nuevo_stock else None
            )

        elif opcion == "4":
            eliminar(input("Título a eliminar: "))

        elif opcion == "5":
            registrar_cliente()

        elif opcion == "6":
            registrar_venta()

        elif opcion == "7":
            mostrar_ventas()

        elif opcion == "8":
            top_3_vendidos()

        elif opcion == "9":
            reporte_por_autor()

        elif opcion == "10":
            ingresos_totales()

        elif opcion == "11":
            mostrar_clientes()

        elif opcion == "12":
            mostrar_libros()

        elif opcion == "0":
            break

        else:
            print("Opción inválida")


menu()


        

        
    







