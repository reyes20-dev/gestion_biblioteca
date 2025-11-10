from pydantic import BaseModel
from typing import Optional # ¡Esta es la línea crucial que faltó!

# creamos una clase libro para tener un tipo de molde de como deben de ser nuestros datos
# BaseModel se encarga de asegurarse que los tipos de datos sean los establecidos 
class Libro(BaseModel):
    id: int
    titulo: str
    autor: str
    anio: int
    genero: str
    disponible: bool = True

# Nuevo: Modelo para recibir datos al CREAR un libro (sin ID, ya que se genera en el backend)
class LibroCreate(BaseModel):
    titulo: str
    autor: str
    anio: int
    genero: str
    disponible: bool = True
    
# Nuevo: Modelo para recibir datos al ACTUALIZAR (PATCH), todos los campos son opcionales
class LibroUpdate(BaseModel):
    titulo: Optional[str] = None
    autor: Optional[str] = None
    anio: Optional[int] = None
    genero: Optional[str] = None
    disponible: Optional[bool] = None