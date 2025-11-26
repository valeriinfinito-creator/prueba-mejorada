libros = [
    {"id": 1, "titulo": "Un mundo feliz", "categoria": "ciencia ficcion", "autor": "Aldous Huxley", "precio": 20000, "stock": 10},
    {"id": 2, "titulo": "Orgullo y prejuicio", "categoria": "romance", "autor": "Jane Austen", "precio": 18000, "stock": 8},
    {"id": 3, "titulo": "Hamlet", "categoria": "teatro", "autor": "William Shakespeare", "precio": 16000, "stock": 6},
    {"id": 4, "titulo": "Cien años de soledad", "categoria": "realismo", "autor": "Gabriel Garcia", "precio": 14000, "stock": 4},
    {"id": 5, "titulo": "El principito", "categoria": "novela", "autor": "Antoine de Saint", "precio": 12000, "stock": 2}
]

contador_ids = 6


def mostrar_libros():
    for libro in libros:
        print(libro)


def consultar_libro(titulo):
    for libro in libros:
        if libro["titulo"].lower() == titulo.lower():
            return libro
    return None


def registrar_libro(titulo, categoria, autor, precio, stock):
    global contador_ids

    nuevo = {
        "id": contador_ids,
        "titulo": titulo,
        "categoria": categoria,
        "autor": autor,
        "precio": precio,
        "stock": stock
    }

    libros.append(nuevo)
    contador_ids += 1
    print("Libro agregado correctamente")


def actualizar(titulo, categoria, autor, precio, stock):
    libro = consultar_libro(titulo)

    if not libro:
        print("Libro no encontrado")
        return

    if categoria:
        libro["categoria"] = categoria
    if autor:
        libro["autor"] = autor
    if precio:
        libro["precio"] = precio
    if stock:
        libro["stock"] = stock

    print("Libro actualizado")


def eliminar(titulo):
    libro = consultar_libro(titulo)
    if libro:
        libros.remove(libro)
        print("Libro eliminado")
    else:
        print("No encontrado")












