def crear_pelicula(titulo: str, director: str, anho: int, genero: str) -> dict:
    """Crea una película pendiente y sin nota (None)."""
    return {
        "titulo": titulo,
        "director": director,
        "anho": anho,
        "genero": genero,
        "puntuacion": None,
        "vista": False
    }

def buscar_pelicula(catalogo: list, titulo: str) -> int:
    """Busca una película por título y devuelve su índice o -1."""
    for i, peli in enumerate(catalogo):
        if peli["titulo"].lower() == titulo.lower():
            return i
    return -1

def actualizar_nota_y_vista(catalogo: list, indice: int, nota: float) -> None:
    """Marca como vista y asigna la nota."""
    catalogo[indice]["vista"] = True
    catalogo[indice]["puntuacion"] = nota

def editar_pelicula(catalogo: list, indice: int, datos_nuevos: dict) -> None:
    """Actualiza los campos de una película (incluyendo nota si existe)."""
    catalogo[indice].update(datos_nuevos)

def eliminar_pelicula(catalogo: list, indice: int) -> None:
    """Elimina la película de la lista."""
    catalogo.pop(indice)