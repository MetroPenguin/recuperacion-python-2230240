from dataclasses import dataclass


@dataclass
class Libro:
    id_libro: str
    titulo: str
    autor: str
    anio: int
    disponible: bool = True  # Por defecto, al registrar un libro está disponible
