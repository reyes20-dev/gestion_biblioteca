# backend/services/grafo_service.py
import json
import os
from backend.services.libro_services import obtener_libros

# Rutas de archivos (Persistencia simple para el grafo)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, '..', 'data')
USUARIOS_FILE = os.path.join(DATA_DIR, 'usuarios.json')
PRESTAMOS_FILE = os.path.join(DATA_DIR, 'prestamos.json') # Representa las Aristas

class GrafoBiblioteca:
    def __init__(self):
        # Lista de Adyacencia: { id_usuario: [id_libro1, id_libro2] }
        self.grafo = {} 
        self.usuarios = []
        self.cargar_datos()

    def cargar_datos(self):
        # Cargar Usuarios (Nodos A)
        if os.path.exists(USUARIOS_FILE):
            with open(USUARIOS_FILE, 'r') as f:
                self.usuarios = json.load(f)
        
        # Cargar Préstamos (Aristas)
        if os.path.exists(PRESTAMOS_FILE):
            with open(PRESTAMOS_FILE, 'r') as f:
                self.grafo = json.load(f)
                # Convertir claves de string a int (JSON guarda claves como string)
                self.grafo = {int(k): v for k, v in self.grafo.items()}

    def guardar_datos(self):
        # Guardar cambios en JSON
        with open(USUARIOS_FILE, 'w') as f:
            json.dump(self.usuarios, f, indent=4)
        with open(PRESTAMOS_FILE, 'w') as f:
            json.dump(self.grafo, f, indent=4)

    # --- Operaciones de Nodos (Usuarios) ---
    def crear_usuario(self, usuario_data):
        nuevo_id = (max([u['id'] for u in self.usuarios]) if self.usuarios else 0) + 1
        nuevo_usuario = usuario_data.model_dump()
        nuevo_usuario['id'] = nuevo_id
        self.usuarios.append(nuevo_usuario)
        
        # Inicializar nodo en el grafo
        self.grafo[nuevo_id] = [] 
        self.guardar_datos()
        return nuevo_usuario

    def obtener_usuarios(self):
        return self.usuarios

    # --- Operaciones de Aristas (Préstamos) ---
    def realizar_prestamo(self, usuario_id: int, libro_id: int):
        """Crea una arista dirigida de Usuario -> Libro"""
        if usuario_id not in self.grafo:
            self.grafo[usuario_id] = []
        
        if libro_id not in self.grafo[usuario_id]:
            self.grafo[usuario_id].append(libro_id)
            self.guardar_datos()
            return True
        return False # Ya tiene el libro

    def devolver_libro(self, usuario_id: int, libro_id: int):
        """Elimina la arista entre Usuario y Libro"""
        if usuario_id in self.grafo and libro_id in self.grafo[usuario_id]:
            self.grafo[usuario_id].remove(libro_id)
            self.guardar_datos()
            return True
        return False

    # --- Optimización (Búsqueda eficiente) ---
    def obtener_libros_de_usuario(self, usuario_id: int):
        """
        Usa el grafo para obtener O(1) los IDs de libros prestados
        y luego busca sus detalles.
        """
        ids_libros = self.grafo.get(usuario_id, [])
        todos_libros = obtener_libros() # Traemos del servicio existente
        
        # Filtrar solo los libros que están en las aristas del usuario
        mis_libros = [l for l in todos_libros if l['id'] in ids_libros]
        return mis_libros

# Instancia global del grafo
grafo = GrafoBiblioteca()