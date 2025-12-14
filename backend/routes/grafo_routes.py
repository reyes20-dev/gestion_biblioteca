# backend/routes/grafo_routes.py
from fastapi import APIRouter, HTTPException
from backend.services.grafo_service import grafo
from backend.models.usuario import Usuario, UsuarioCreate

router = APIRouter()

@router.post("/usuarios", response_model=Usuario)
def crear_usuario(usuario: UsuarioCreate):
    return grafo.crear_usuario(usuario)

@router.get("/usuarios")
def listar_usuarios():
    return grafo.obtener_usuarios()

# Endpoint de GRAFO: Crear Relación (Préstamo)
@router.post("/prestamo/{usuario_id}/{libro_id}")
def prestar_libro(usuario_id: int, libro_id: int):
    exito = grafo.realizar_prestamo(usuario_id, libro_id)
    if exito:
        return {"mensaje": "Préstamo registrado (Arista creada)"}
    raise HTTPException(status_code=400, detail="El préstamo ya existe o error en datos")

# Endpoint de GRAFO: Eliminar Relación (Devolución)
@router.delete("/prestamo/{usuario_id}/{libro_id}")
def devolver_libro(usuario_id: int, libro_id: int):
    exito = grafo.devolver_libro(usuario_id, libro_id)
    if exito:
        return {"mensaje": "Libro devuelto (Arista eliminada)"}
    raise HTTPException(status_code=404, detail="Préstamo no encontrado")

# Endpoint de OPTIMIZACIÓN: Obtener libros por nodo Usuario
@router.get("/usuarios/{usuario_id}/libros")
def libros_de_usuario(usuario_id: int):
    return grafo.obtener_libros_de_usuario(usuario_id)