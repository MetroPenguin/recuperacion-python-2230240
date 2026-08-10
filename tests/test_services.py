import pytest
from recuperacion_python_2230240.services import (
    registrar_libro,
    obtener_todos,
    buscar_por_id,
    actualizar_libro,
    eliminar_libro,
    registrar_prestamo,
    registrar_devolucion,
    contar_libros_disponibles,
    buscar_libros_por_autor,
    limpiar_base_datos
)

# Fixture de pytest: Esto se ejecuta automáticamente ANTES de cada prueba
# para asegurar que la lista de libros empiece limpia y no se mezclen datos.
@pytest.fixture(autouse=True)
def setup_y_teardown():
    limpiar_base_datos()
    yield
    limpiar_base_datos()

# ==========================================
# 3 PRUEBAS DE FUNCIONAMIENTO NORMAL
# ==========================================

def test_registrar_libro_exitoso():
    libro = registrar_libro("LIB-001", "El Principito", "Antoine de Saint-Exupéry", 1943)
    assert libro.id_libro == "LIB-001"
    assert libro.disponible is True
    assert len(obtener_todos()) == 1

def test_registrar_prestamo_exitoso():
    registrar_libro("LIB-002", "1984", "George Orwell", 1949)
    libro_prestado = registrar_prestamo("LIB-002")
    
    assert libro_prestado.disponible is False
    assert contar_libros_disponibles() == 0

def test_buscar_libros_por_autor():
    registrar_libro("LIB-003", "Ficciones", "Jorge Luis Borges", 1944)
    registrar_libro("LIB-004", "El Aleph", "Jorge Luis Borges", 1949)
    registrar_libro("LIB-005", "Pedro Páramo", "Juan Rulfo", 1955)

    resultados = buscar_libros_por_autor("Jorge Luis Borges")
    
    assert len(resultados) == 2
    assert resultados[0].autor == "Jorge Luis Borges"

# ==========================================
# 2 PRUEBAS DE CASOS LÍMITE
# ==========================================

def test_contar_libros_disponibles_lista_vacia():
    # Caso límite: Verificar el conteo cuando la base de datos está totalmente vacía
    disponibles = contar_libros_disponibles()
    assert disponibles == 0

def test_registrar_prestamo_ya_prestado():
    # Caso límite: Intentar cambiar de estado un libro que ya tiene ese estado
    registrar_libro("LIB-006", "Dune", "Frank Herbert", 1965)
    registrar_prestamo("LIB-006")  # Primer préstamo (exitoso)

    # El segundo intento debe lanzar un ValueError
    with pytest.raises(ValueError, match="ya se encuentra prestado"):
        registrar_prestamo("LIB-006")

# ==========================================
# 2 PRUEBAS DE DATOS INCORRECTOS O INVÁLIDOS
# ==========================================

def test_registrar_libro_id_duplicado():
    registrar_libro("LIB-007", "Drácula", "Bram Stoker", 1897)

    # Dato inválido: Intentar usar el mismo ID
    with pytest.raises(ValueError, match="Ya existe un libro con ese ID"):
        registrar_libro("LIB-007", "Frankenstein", "Mary Shelley", 1818)

def test_actualizar_libro_no_existente():
    # Dato inválido: Intentar modificar un libro que no existe en el registro
    with pytest.raises(ValueError, match="No se puede actualizar"):
        actualizar_libro("LIB-999", "Nuevo Título", "Autor", 2024)

# ==========================================
# 1 PRUEBA DE BÚSQUEDA SIN RESULTADOS
# ==========================================

def test_buscar_libros_autor_inexistente():
    registrar_libro("LIB-008", "Cien años de soledad", "García Márquez", 1967)

    resultados = buscar_libros_por_autor("J.K. Rowling")
    
    # Debe devolver una lista vacía
    assert resultados == []
    assert len(resultados) == 0