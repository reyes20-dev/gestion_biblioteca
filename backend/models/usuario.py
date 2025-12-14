# backend/models/usuario.py
from pydantic import BaseModel
from typing import Optional

class Usuario(BaseModel):
    id: int
    nombre: str
    email: str

class UsuarioCreate(BaseModel):
    nombre: str
    email: str