from recuperacion_python_2230240.services import (
    actualizar_libro,
    buscar_libros_por_autor,
    buscar_por_id,
    contar_libros_disponibles,
    eliminar_libro,
    obtener_todos,
    registrar_devolucion,
    registrar_libro,
    registrar_prestamo,
)


def mostrar_menu():
    print("\n" + "=" * 40)
    print(" 📚 SISTEMA DE BIBLIOTECA (Variante 02)")
    print("=" * 40)
    print("1. Registrar un libro")
    print("2. Mostrar todos los libros")
    print("3. Buscar libro por ID")
    print("4. Actualizar libro")
    print("5. Eliminar libro")
    print("-" * 40)
    print("6. Registrar préstamo")
    print("7. Registrar devolución")
    print("8. Ver cantidad de libros disponibles")
    print("9. Buscar libros por autor")
    print("-" * 40)
    print("0. Salir")
    print("=" * 40)


def main():
    while True:
        mostrar_menu()
        opcion = input("Elige una opción: ")

        try:
            if opcion == "1":
                id_libro = input("ID del libro: ")
                titulo = input("Título: ")
                autor = input("Autor: ")
                anio = int(input("Año de publicación: "))
                registrar_libro(id_libro, titulo, autor, anio)
                print("✅ Libro registrado con éxito.")

            elif opcion == "2":
                libros = obtener_todos()
                if not libros:
                    print("⚠️ No hay libros registrados aún.")
                else:
                    for lib in libros:
                        estado = "Disponible" if lib.disponible else "Prestado"
                        print(
                            f"[{lib.id_libro}] {lib.titulo} - {lib.autor} ({lib.anio}) -> {estado}"
                        )

            elif opcion == "3":
                id_libro = input("ID del libro a buscar: ")
                libro = buscar_por_id(id_libro)
                if libro:
                    estado = "Disponible" if libro.disponible else "Prestado"
                    print(f"📖 Encontrado: {libro.titulo} - {libro.autor} ({estado})")
                else:
                    print("❌ Libro no encontrado.")

            elif opcion == "4":
                id_libro = input("ID del libro a actualizar: ")
                titulo = input("Nuevo título: ")
                autor = input("Nuevo autor: ")
                anio = int(input("Nuevo año: "))
                actualizar_libro(id_libro, titulo, autor, anio)
                print("✅ Libro actualizado con éxito.")

            elif opcion == "5":
                id_libro = input("ID del libro a eliminar: ")
                eliminar_libro(id_libro)
                print("✅ Libro eliminado con éxito.")

            elif opcion == "6":
                id_libro = input("ID del libro a prestar: ")
                registrar_prestamo(id_libro)
                print("✅ Préstamo registrado.")

            elif opcion == "7":
                id_libro = input("ID del libro a devolver: ")
                registrar_devolucion(id_libro)
                print("✅ Devolución registrada.")

            elif opcion == "8":
                cantidad = contar_libros_disponibles()
                print(f"📚 Hay {cantidad} libro(s) disponible(s) actualmente.")

            elif opcion == "9":
                autor = input("Nombre del autor a buscar: ")
                resultados = buscar_libros_por_autor(autor)
                if not resultados:
                    print("❌ No se encontraron libros de ese autor.")
                else:
                    print(f"Libros de {autor}:")
                    for lib in resultados:
                        print(f"  - {lib.titulo} ({lib.anio})")

            elif opcion == "0":
                print("Saliendo del sistema... ¡Nos vemos!")
                break

            else:
                print("❌ Opción no válida. Intenta de nuevo.")

        except ValueError as e:
            # Esto atrapa tanto las validaciones de services.py como si el usuario escribe letras en el año
            if "invalid literal for int()" in str(e):
                print("❌ Error: El año debe ser un número entero.")
            else:
                print(f"❌ Error: {e}")


if __name__ == "__main__":
    main()
