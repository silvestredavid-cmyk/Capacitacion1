from database.conexion import obtener_conexion

def obtener_estudiantes():
    conn = obtener_conexion()
    estudiantes = conn.execute('SELECT * FROM estudiantes').fetchall()
    conn.close()
    return estudiantes

def insertar_estudiante(nombre, apellidos, fecha_nacimiento):
    conn = obtener_conexion()
    conn.execute('INSERT INTO estudiantes (nombre, apellidos, fecha_nacimiento) VALUES (?, ?, ?)', (nombre, apellidos, fecha_nacimiento))
    conn.commit()
    conn.close()

def obtener_estudiante(id):
    conn = obtener_conexion()
    estudiante = conn.execute('SELECT * FROM estudiantes WHERE id = ?', (id,)).fetchone()
    conn.close()
    return estudiante

def actualizar_estudiante(id, nombre, apellidos, fecha_nacimiento):
    conn = obtener_conexion()
    conn.execute('UPDATE estudiantes SET nombre=?, apellidos=?, fecha_nacimiento=? WHERE id=?', 
                 (nombre, apellidos, fecha_nacimiento, id))
    conn.commit()
    conn.close()

def eliminar_estudiante(id):
    conn = obtener_conexion()
    conn.execute('DELETE FROM estudiantes WHERE id=?', (id,))
    conn.commit()
    conn.close()
