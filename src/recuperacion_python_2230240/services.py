from .models import Libro

# Nuestra base de datos en memoria
libros_db = []

def registrar_libro(id_libro: str, titulo: str, autor: str, anio: int) -> Libro:
    """Registra un nuevo libro validando que no haya IDs duplicados."""
    # Validación básica de datos
    if not id_libro or not titulo or not autor:
        raise ValueError("El ID, título y autor son obligatorios.")
    if anio <= 0:
        raise ValueError("El año debe ser un número positivo.")
    
    # Evitar identificadores duplicados
    if buscar_por_id(id_libro):
        raise ValueError("Ya existe un libro con ese ID.")
    
    nuevo_libro = Libro(id_libro, titulo, autor, anio)
    libros_db.append(nuevo_libro)
    return nuevo_libro

def obtener_todos() -> list[Libro]:
    """Muestra todos los libros registrados."""
    return libros_db

def buscar_por_id(id_libro: str) -> Libro | None:
    """Busca un libro por su ID. Devuelve None si no existe."""
    for libro in libros_db:
        if libro.id_libro == id_libro:
            return libro
    return None

def actualizar_libro(id_libro: str, titulo: str, autor: str, anio: int) -> Libro:
    """Actualiza la información de un libro existente."""
    libro = buscar_por_id(id_libro)
    if not libro:
        raise ValueError("No se puede actualizar. El libro no existe.")
    
    libro.titulo = titulo
    libro.autor = autor
    libro.anio = anio
    return libro

def eliminar_libro(id_libro: str) -> bool:
    """Elimina un libro de la lista."""
    libro = buscar_por_id(id_libro)
    if not libro:
        raise ValueError("No se puede eliminar. El libro no existe.")
    
    libros_db.remove(libro)
    return True

# ==========================================
# FUNCIONES ESPECÍFICAS DE LA VARIANTE 02
# ==========================================

def registrar_prestamo(id_libro: str) -> Libro:
    """Registra el préstamo de un libro, cambiando su estado a No Disponible."""
    libro = buscar_por_id(id_libro)
    if not libro:
        raise ValueError("El libro no existe.")
    if not libro.disponible:
        raise ValueError("El libro ya se encuentra prestado.")
    
    libro.disponible = False
    return libro

def registrar_devolucion(id_libro: str) -> Libro:
    """Registra la devolución de un libro."""
    libro = buscar_por_id(id_libro)
    if not libro:
        raise ValueError("El libro no existe.")
    if libro.disponible:
        raise ValueError("El libro no estaba prestado (ya está disponible).")
    
    libro.disponible = True
    return libro

def contar_libros_disponibles() -> int:
    """Calcula cuántos libros están disponibles actualmente."""
    disponibles = 0
    for libro in libros_db:
        if libro.disponible:
            disponibles += 1
    return disponibles

def buscar_libros_por_autor(autor: str) -> list[Libro]:
    """Filtra y devuelve todos los libros de un autor específico."""
    resultados = []
    for libro in libros_db:
        # Usamos .lower() para que no importe si escriben en mayúsculas o minúsculas
        if libro.autor.lower() == autor.lower():
            resultados.append(libro)
    return resultados

def limpiar_base_datos():
    """Función de apoyo para limpiar la lista durante las pruebas."""
    libros_db.clear()