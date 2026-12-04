from fastapi import FastAPI, HTTPException
from proyecto_api.app.database import inicializar_db
from proyecto_api.app.modelos import Videojuego_Crear, Videojuego_Respuesta
from proyecto_api.app.logic import logic

app = FastAPI(titulo = "Catálogo de Videojugos")

inicializar_db()

@app.post("/items", response_model = Videojuego_Respuesta)
def crear_item(datos: Videojuego_Crear):
    return logic.crear_videojuego(datos)

@app.get("/items", response_model = list[Videojuego_Respuesta])
def lista_item():
    return logic.listar_videojuego()

@app.get("/items/{id}", response_model = Videojuego_Respuesta)
def obtener_item(id: int):
    videojuego = logic.obtener_videojuego_id(id)
    if videojuego is None:
        raise HTTPException(status_code = 404, detail = "ID no encontrado.")
    return videojuego

@app.put("/items/{id}", response_model = Videojuego_Respuesta)
def actualizar_item(id: int, datos = Videojuego_Crear):
    videojuego_actualizado = logic.actualizar_videojuego(id, datos)
    if videojuego_actualizado is None:
        raise HTTPException(status_code = 404, detail = "ID no encontrado")
    return videojuego_actualizado

@app.delete("/items/{id}")
def eliminar_item(id: int):
    videojuego_eliminado = logic.elimiar_videojuego(id)
    if not videojuego_eliminado:
        raise HTTPException(status_code = 404, detail = "Videojuego no encontrado")
    return {"Videojuego eliminado correctamente"}

