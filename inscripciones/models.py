from database.conexion import obtener_conexion

def obtener_inscripciones():
    conn = obtener_conexion()
    inscripciones = conn.execute("""
        SELECT i.id, i.fecha, e.nombre || ' ' || e.apellidos as estudiante, c.descripcion as curso
        FROM inscripciones i
        JOIN estudiantes e ON i.estudiante_id = e.id
        JOIN cursos c ON i.curso_id = c.id
    """).fetchall()
    conn.close()
    return inscripciones

def insertar_inscripcion(fecha, estudiante_id, curso_id):
    conn = obtener_conexion()
    conn.execute('INSERT INTO inscripciones (fecha, estudiante_id, curso_id) VALUES (?, ?, ?)', (fecha, estudiante_id, curso_id))
    conn.commit()
    conn.close()

def eliminar_inscripcion(id):
    conn = obtener_conexion()
    conn.execute('DELETE FROM inscripciones WHERE id=?', (id,))
    conn.commit()
    conn.close()
