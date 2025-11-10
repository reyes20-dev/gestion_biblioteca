# este proyecto consistiria un sistema de gestion de biblioteca con un breve CRUD y buena diseno de UI
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.routes import libro_routes


# creamos la aplicacion fastAPI
app = FastAPI()

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["hhttp://localhost:5173/"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(libro_routes.router)
