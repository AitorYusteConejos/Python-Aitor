import sqlite3

conexion = sqlite3.connect("concesionario.db")

cursor = conexion.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS coches (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    marca TEXT,
    modelo TEXT,
    precio REAL,
    anio INTEGER
    )
""")