from fastapi import APIRouter, HTTPException, status
from backend.models.libro import Libro, LibroCreate, LibroUpdate
from backend.services import libro_services


router = APIRouter()

# creamos un endpoint con una funcion la cual "obtiene" la lista de datos utilizando la funcion creada en el modulo servicios
@router.get("/libros") 
def get_libros():
    return libro_services.obtener_libros()

# creamos un endpoint con una funcion la cual "obtiene" el valor dado y lo busca utilizando la funcion "buscar_libro" creada en el modulo servicios
@router.get("/libros/{id}")
def get_libro(id: int):
    libro = libro_services.buscar_libro(id)
    if libro:
        return libro
    # En lugar de return {"mensaje"...}, lanza un error 404 real:
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No se encontró el libro")


# NUEVO: Crear un libro (POST)
@router.post("/libros", response_model=Libro, status_code=status.HTTP_201_CREATED)
def create_libro(libro: LibroCreate): # Usa el modelo sin ID
    nuevo_libro = libro_services.crear_libro(libro)
    return nuevo_libro

# NUEVO: Actualizar un libro (PATCH - para actualización parcial)
@router.patch("/libros/{id}", response_model=Libro) 
def update_libro(id: int, libro_data: LibroUpdate): # Usa el modelo con campos opcionales
    # Usamos .model_dump(exclude_unset=True) para obtener solo los campos enviados
    libro_dict = libro_data.model_dump(exclude_unset=True) 
    libro_actualizado = libro_services.actualizar_libro(id, libro_dict)
    
    if libro_actualizado:
        return libro_actualizado
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No se encontró el libro para actualizar")

# NUEVO: Eliminar un libro (DELETE)
@router.delete("/libros/{id}", status_code=status.HTTP_204_NO_CONTENT) # 204 No Content es estándar para eliminación
def delete_libro(id: int):
    if libro_services.eliminar_libro(id):
        # Retorna 204 (Sin Contenido) si fue exitoso
        return 
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No se encontró el libro para eliminar")