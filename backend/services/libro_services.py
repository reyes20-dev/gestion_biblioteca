from backend.data.datos import biblioteca


# creamos una funcion que nos retorne la lista "biblioteca"
def obtener_libros():
    return biblioteca

# creamos una funcion que nos permita buscar libros dentro de la lista 
# le especificamos a la funciona que va a buscar el libro con un dato de tipo INT
# creamos un for para iterar dentro de la lista y que asi nos permite buscar por ese "Id"
# finalmente con el if comparar los valores 
def buscar_libro( id : int ):
    for libro in biblioteca:
        # usamos esto ya que i representa cada libro dentro del la lista por lo siguiente usamos [] para acceder a un valor dentro de un diccionario
        # en este caso al valor que queremos acceder es al "id" para finalmente decir que si este valor es igual (==) al que estamos buscando nos lo retorne
        if libro["id"] == id:
            return libro
    # dejamos este mensaje "else" por fuera del for para que nos permita iterar sobre todos los libros
    return {"mensaje" : "No se encontro el libro"}

# NUEVO: Función para crear un libro
def crear_libro(libro_data):
    # Generar nuevo ID (usando el máximo actual + 1)
    max_id = max(libro['id'] for libro in biblioteca) if biblioteca else 0
    nuevo_libro = libro_data.model_dump()
    nuevo_libro["id"] = max_id + 1
    
    # Agregar a la lista
    biblioteca.append(nuevo_libro)
    
    return nuevo_libro

# NUEVO: Función para actualizar un libro (actualización parcial)
def actualizar_libro(id: int, datos_actualizados: dict):
    for i, libro in enumerate(biblioteca):
        if libro["id"] == id:
            # Excluir 'id' de la actualización para evitar cambiarlo
            datos_para_actualizar = {k: v for k, v in datos_actualizados.items() if k != 'id'}
            
            # Actualiza el diccionario del libro en la lista
            biblioteca[i].update(datos_para_actualizar)
            return biblioteca[i]
            
    return None # Libro no encontrado

# NUEVO: Función para eliminar un libro
def eliminar_libro(id: int):
    for i, libro in enumerate(biblioteca):
        if libro["id"] == id:
            del biblioteca[i]
            return True # Eliminación exitosa
            
    return False # Libro no encontrado