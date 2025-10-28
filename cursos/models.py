from database.conexion import obtener_conexion

def obtener_cursos():
    conn = obtener_conexion()
    cursos = conn.execute('SELECT * FROM cursos').fetchall()
    conn.close()
    return cursos

def insertar_curso(descripcion, horas):
    conn = obtener_conexion()
    conn.execute('INSERT INTO cursos (descripcion, horas) VALUES (?, ?)', (descripcion, horas))
    conn.commit()
    conn.close()

def obtener_curso(id):
    conn = obtener_conexion()
    curso = conn.execute('SELECT * FROM cursos WHERE id = ?', (id,)).fetchone()
    conn.close()
    return curso

def actualizar_curso(id, descripcion, horas):
    conn = obtener_conexion()
    conn.execute('UPDATE cursos SET descripcion=?, horas=? WHERE id=?', (descripcion, horas, id))
    conn.commit()
    conn.close()

def eliminar_curso(id):
    conn = obtener_conexion()
    conn.execute('DELETE FROM cursos WHERE id=?', (id,))
    conn.commit()
    conn.close()
