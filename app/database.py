import sqlite3

DB_NOMBRE = "catalogo_videojuegos.db"


"""Crea y devulve la conexion a la base de datos configurada con Row."""
def obtener_conexion():
    conexion = sqlite3.connect(DB_NOMBRE)
    conexion.row_factory = sqlite3.Row
    return conexion


"""Crea la tabla videojugos en la base de datos si no existe."""
def inicializar_db():
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS videojuegos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        titulo TEXT NOT NULL,
        descripcion TEXT NOT NULL,
        genero TEXT NOT NULL,
        precio REAL NOT NULL
        )
    """)
    conexion.commit()
    conexion.close()