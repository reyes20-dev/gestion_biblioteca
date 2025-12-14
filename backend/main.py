from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# --- CORRECCIÓN AQUÍ ---
# Tu archivo se llama 'libro_routes.py', así que importamos eso:
from backend.routes import libro_routes  

app = FastAPI()

origins = [
    "http://localhost:5173",
    "http://localhost:3000",
    "http://127.0.0.1:5173",
    "*"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- CORRECCIÓN AQUÍ TAMBIÉN ---
# Usamos el modulo 'libro_routes' que acabamos de importar
app.include_router(libro_routes.router)

@app.get("/")
def read_root():
    return {"mensaje": "API funcionando"}