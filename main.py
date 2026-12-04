from fastapi import FastAPI, HTTPException
from app.database import inicializar_db
from app.modelos import Videojuego_Crear, Videojuego_Respuesta
from app import logic
import logging

logging.basicConfig(level = logging.INFO, format = "%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

app = FastAPI(title = "Catálogo de Videojugos")

inicializar_db()

logger.info("Base de datos inicializada y API arrancada.")

@app.post("/items", response_model = Videojuego_Respuesta)
def crear_item(datos: Videojuego_Crear):
    return logic.crear_videojuegos(datos)

@app.get("/items", response_model = list[Videojuego_Respuesta])
def lista_item():
    return logic.listar_videojuegos()

@app.get("/items/{id}", response_model = Videojuego_Respuesta)
def obtener_item(id: int):
    videojuego = logic.obtener_videojuego_id(id)
    if videojuego is None:
        logger.warning(f"Videojuego con ID {id} no encontrado.")
        raise HTTPException(status_code = 404, detail = "ID no encontrado.")
    return videojuego

@app.put("/items/{id}", response_model = Videojuego_Respuesta)
def actualizar_item(id: int, datos: Videojuego_Crear):
    videojuego_actualizado = logic.actualizar_videojuego(id, datos)
    if videojuego_actualizado is None:
        raise HTTPException(status_code = 404, detail = "ID no encontrado")
    return videojuego_actualizado

@app.delete("/items/{id}")
def eliminar_item(id: int):
    videojuego_eliminado = logic.eliminar_videojuego(id)
    if not videojuego_eliminado:
        raise HTTPException(status_code = 404, detail = "Videojuego no encontrado")
    return {"Videojuego eliminado correctamente"}

