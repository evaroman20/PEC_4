import sqlite3

DB_NOMBRE = "catalogo_videojuegos.db"

def obtener_conexion():
    conexion = sqlite3.connect(DB_NOMBRE)
    conexion.row_factory = sqlite3.Row
    return conexion

def inicializar_db():
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS videjuegos (
        id INTEGER PRIMARY KEY AUTOINCREMENTS,
        titulo TEXT NOT NULL,
        descripcion TEXT NOT NULL,
        genero TEXT NOT NULL,
        precio REAL NOT NULL
        )
    """)
    conexion.commit()
    conexion.close()