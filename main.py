from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os

app = FastAPI()

# Permitir que React (o cualquier frontend) consuma esta API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    # En un caso real aquí harías una consulta a la BD
    db_url = os.getenv("DATABASE_URL", "No conectada")
    return {
        "status": "success",
        "message": "FastAPI optimizado para producción ejecutándose correctamente.",
        "db_connection_string": db_url
    }