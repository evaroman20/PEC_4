from app.database import obtener_conexion
from app.modelos import Videojuego_Crear, Videojuego_Respuesta
import logging

logger = logging.getLogger(__name__)

"""Inserta un nuevo videjuego en la BD y muestra lo creado."""
def crear_videojuegos(datos: Videojuego_Crear):
    conn = obtener_conexion()
    logger.info(f"Videojuego creado con ID {nuevo_id}: {datos.titulo}")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO videojuegos (titulo, descripcion, genero, precio) VALUES (?, ?, ?, ?)",
        (datos.titulo, datos.descripcion, datos.genero, datos.precio)
    )

    conn.commit()
    nuevo_id = cursor.lastrowid
    conn.close()

    return Videojuego_Respuesta(
        id = nuevo_id,
        titulo = datos.titulo,
        descripcion = datos.descripcion,
        genero = datos.genero,
        precio = datos.precio
    )


"""Recupera la lista de los videojuegos creados en la base de datos."""
def listar_videojuegos() -> list[Videojuego_Respuesta]:
    conn = obtener_conexion()
    resultados = conn.execute("SELECT * FROM videojuegos").fetchall()
    conn.close()
    logger.info(f"Listado consultado: {len(resultados)} videojuegos encontrados.")

    return [Videojuego_Respuesta(**dict(fila)) for fila in resultados]


"""Busca un videojugo por su ID."""
def obtener_videojuego_id(videojuego_id: int):
    conn = obtener_conexion()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM videojuegos WHERE id = ?", (videojuego_id,))
    fila = cursor.fetchone()
    conn.close()

    if fila is None:
        return None

    return Videojuego_Respuesta(**dict(fila))


"""Actualiza un videojuego por su ID."""
def actualizar_videojuego(videojuego_id: int, datos: Videojuego_Crear):
    conn = obtener_conexion()
    cursor = conn.cursor()

    cursor.execute("SELECT 1 FROM videojuegos WHERE id = ?", (videojuego_id,))
    if cursor.fetchone() is None:
        conn.close()
        return None

    cursor.execute(
        """UPDATE videojuegos
        SET titulo = ?, descripcion = ?, genero = ?, precio = ?
        WHERE id = ?""",
        (datos.titulo, datos.descripcion, datos.genero, datos.precio, videojuego_id)
    )
    conn.commit()
    logger.info(f"Videojuego con ID {videojuego_id} eliminado.")
    conn.close()

    return Videojuego_Respuesta(
        id = videojuego_id,
        titulo = datos.titulo,
        descripcion = datos.descripcion,
        genero = datos.genero,
        precio = datos.precio
    )


"""Elimina un videojuego por su ID."""
def eliminar_videojuego(videojuego_id: int):
    conn = obtener_conexion()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM videojuegos WHERE id = ?", (videojuego_id,))

    if cursor.rowcount == 0:
        conn.close()
        return False

    conn.commit()
    conn.close()
    return True