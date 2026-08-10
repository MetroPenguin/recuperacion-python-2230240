# Sistema de Biblioteca 

## Datos del estudiante
- **Nombre completo:** Jose Carlos Arratia Villanueva
- **Matrícula:** 2230240
- **Grupo:** IM-1
- **Número de variante:** 02

## Nombre del proyecto
Sistema de Gestión de Biblioteca en Consola.

## Descripción
Este programa es una aplicación de línea de comandos desarrollada en Python que permite gestionar el inventario de una pequeña biblioteca. Resuelve el problema de llevar un control en tiempo real de los libros registrados, permitiendo saber cuáles están disponibles y cuáles han sido prestados.

## Funcionalidades
El sistema implementa operaciones CRUD completas y funciones específicas, incluyendo:
1. Registrar libros nuevos (validando que no se dupliquen IDs).
2. Mostrar todos los libros registrados y su estado actual.
3. Buscar, actualizar y eliminar libros mediante su identificador.
4. Registrar el préstamo de un libro (cambia su estado a "No disponible").
5. Registrar la devolución de un libro prestado.
6. Consultar el total de libros disponibles.
7. Filtrar el inventario para buscar libros por nombre de autor.

## Estructura del proyecto
- `src/`: Contiene el código fuente del proyecto, dividido modularmente en `main.py` (interfaz), `models.py` (estructuras de datos) y `services.py` (lógica de negocio).
- `tests/`: Contiene el archivo `test_services.py` con las pruebas unitarias automatizadas.
- `pyproject.toml` y `uv.lock`: Archivos de configuración para gestionar las dependencias y la herramienta Ruff.

## Requisitos
Para ejecutar este proyecto es necesario tener instalados:
- Python (versión 3.x).
- `uv` (Gestor de proyectos y ambientes virtuales).
- Git.

## Instalación
Para clonar y preparar el proyecto en una computadora nueva, ejecuta los siguientes comandos:

```bash
git clone https://github.com/MetroPenguin/recuperacion-python-2230240.git
cd recuperacion-python-2230240