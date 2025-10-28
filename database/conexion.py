import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "bd_instituto.db")

def obtener_conexion():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_database():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS cursos(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            descripcion TEXT NOT NULL,
            horas INTEGER NOT NULL
        );
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS estudiantes(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            apellidos TEXT NOT NULL,
            fecha_nacimiento DATE NOT NULL
        );
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS inscripciones(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fecha DATE NOT NULL,
            curso_id INTEGER NOT NULL,
            estudiante_id INTEGER NOT NULL,
            FOREIGN KEY (curso_id) REFERENCES cursos(id),
            FOREIGN KEY (estudiante_id) REFERENCES estudiantes(id)
        );
    """)

    conn.commit()
    conn.close()

# Inicializa la BD si no existe
init_database()
