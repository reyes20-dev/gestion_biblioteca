# backend/services/libro_services.py
import json
import os
from backend.data.datos import biblioteca as biblioteca_inicial

# Usamos la ruta del archivo datos.py para construir la ruta del JSON
# os.path.abspath(__file__) -> ruta absoluta de este archivo
# os.path.dirname(os.path.abspath(__file__)) -> directorio de 'services'
# '..' -> directorio de 'backend'
# 'data' -> directorio de 'data'
JSON_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
JSON_FILE = os.path.join(JSON_DIR, 'libros.json')


# --- Funciones de I/O para Persistencia ---

def _cargar_datos():
    """
    Carga los datos de los libros desde el archivo JSON.
    Si el archivo no existe o está corrupto, lo inicializa.
    """
    # 1. Asegurarse de que el directorio 'data' exista
    if not os.path.exists(JSON_DIR):
        os.makedirs(JSON_DIR)

    if not os.path.exists(JSON_FILE):
        # 2. Si el archivo no existe, lo inicializa y guarda
        _guardar_datos(biblioteca_inicial)
        return biblioteca_inicial
        
    try:
        # 3. Intentar cargar el JSON
        with open(JSON_FILE, 'r', encoding='utf-8') as f:
            # Si el archivo está vacío (por ejemplo, 0 bytes), json.load fallará
            file_content = f.read()
            if not file_content:
                raise json.JSONDecodeError("Archivo JSON vacío", JSON_FILE, 0)
            
            return json.loads(file_content)
            
    except (json.JSONDecodeError, FileNotFoundError, Exception) as e:
        # En caso de error (JSON corrupto o archivo no encontrado por alguna razón)
        print(f"Error al cargar libros.json. Inicializando con datos por defecto. Error: {e}")
        _guardar_datos(biblioteca_inicial)
        return biblioteca_inicial

def _guardar_datos(datos):
    """Guarda la lista de libros en el archivo JSON."""
    try:
        with open(JSON_FILE, 'w', encoding='utf-8') as f:
            # Usamos indent=4 para que el archivo JSON sea legible
            json.dump(datos, f, indent=4, ensure_ascii=False)
    except Exception as e:
        print(f"ERROR: No se pudo escribir en libros.json. Verifique los permisos. Error: {e}")

# --- Funciones de Servicio Actualizadas ---

def obtener_libros():
    return _cargar_datos()

def buscar_libro( id : int ):
    biblioteca = _cargar_datos() 
    # ... (el resto del código de buscar_libro es el mismo)
    for libro in biblioteca:
        if libro["id"] == id:
            return libro
    return {"mensaje" : "No se encontro el libro"}

def crear_libro(libro_data):
    biblioteca = _cargar_datos() 
    
    # Generar nuevo ID
    max_id = max(libro['id'] for libro in biblioteca) if biblioteca else 0
    nuevo_libro = libro_data.model_dump()
    nuevo_libro["id"] = max_id + 1
    
    # Agregar a la lista
    biblioteca.append(nuevo_libro)
    
    _guardar_datos(biblioteca) # ¡Guardar en el archivo!
    
    return nuevo_libro

def actualizar_libro(id: int, datos_actualizados: dict):
    biblioteca = _cargar_datos()
    
    for i, libro in enumerate(biblioteca):
        if libro["id"] == id:
            datos_para_actualizar = {k: v for k, v in datos_actualizados.items() if k != 'id'}
            biblioteca[i].update(datos_para_actualizar)
            
            _guardar_datos(biblioteca) # ¡Guardar en el archivo!
            return biblioteca[i]
            
    return None # Libro no encontrado

def eliminar_libro(id: int):
    biblioteca = _cargar_datos()
    
    for i, libro in enumerate(biblioteca):
        if libro["id"] == id:
            del biblioteca[i]
            _guardar_datos(biblioteca) # ¡Guardar en el archivo!
            return True # Eliminación exitosa
            
    return False # Libro no encontrado