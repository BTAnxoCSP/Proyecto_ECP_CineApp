import json
import os


def cargar_datos(ruta: str) -> list:
    """
    Carga la lista de películas desde un archivo JSON.

    Args:
        ruta (str): Camino al archivo .json

    Returns:
        list: Lista de diccionarios con las películas.
    """
    try:
        if not os.path.exists(ruta):
            return []
        with open(ruta, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        print("⚠️ Error al leer la base de datos. Iniciando lista vacía.")
        return []


def guardar_datos(ruta: str, datos: list) -> None:
    """
    Guarda la lista de películas en un archivo JSON.

    Args:
        ruta (str): Camino al archivo .json
        datos (list): Lista de diccionarios a guardar.
    """
    try:
        # Aseguramos que la carpeta data existe
        os.makedirs(os.path.dirname(ruta), exist_ok=True)
        with open(ruta, 'w', encoding='utf-8') as f:
            json.dump(datos, f, indent=4, ensure_ascii=False)
    except IOError as e:
        print(f"❌ No se pudieron guardar los datos: {e}")