from pydantic import BaseModel


"""Clase base con la definicion de cada atributo."""
class Videojuego_Base(BaseModel):
    titulo: str
    descripcion: str
    genero: str
    precio: float


"""Modelo de entrada para crear un videojuego."""
class Videojuego_Crear(Videojuego_Base):
    pass


"""Modelo de salida de un videojuego con su ID."""
class Videojuego_Respuesta(Videojuego_Base):
    id: int