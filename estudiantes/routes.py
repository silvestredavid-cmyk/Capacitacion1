from flask import Blueprint, render_template, request, redirect, url_for, flash
from estudiantes.models import obtener_estudiantes, insertar_estudiante, obtener_estudiante, actualizar_estudiante, eliminar_estudiante

estudiantes_bp = Blueprint('estudiantes', __name__, url_prefix='/estudiantes')

@estudiantes_bp.route('/')
def lista_estudiantes():
    estudiantes = obtener_estudiantes()
    return render_template('estudiantes/lista.html', estudiantes=estudiantes)

@estudiantes_bp.route('/nuevo', methods=['GET', 'POST'])
def nuevo_estudiante():
    if request.method == 'POST':
        nombre = request.form['nombre']
        apellidos = request.form['apellidos']
        fecha_nacimiento = request.form['fecha_nacimiento']
        insertar_estudiante(nombre, apellidos, fecha_nacimiento)
        flash('Estudiante agregado correctamente', 'success')
        return redirect(url_for('estudiantes.lista_estudiantes'))
    return render_template('estudiantes/form.html')

@estudiantes_bp.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar_estudiante(id):
    estudiante = obtener_estudiante(id)
    if request.method == 'POST':
        nombre = request.form['nombre']
        apellidos = request.form['apellidos']
        fecha_nacimiento = request.form['fecha_nacimiento']
        actualizar_estudiante(id, nombre, apellidos, fecha_nacimiento)
        flash('Estudiante actualizado correctamente', 'success')
        return redirect(url_for('estudiantes.lista_estudiantes'))
    return render_template('estudiantes/form.html', estudiante=estudiante)

@estudiantes_bp.route('/eliminar/<int:id>')
def eliminar_estudiante_ruta(id):
    eliminar_estudiante(id)
    flash('Estudiante eliminado correctamente', 'success')
    return redirect(url_for('estudiantes.lista_estudiantes'))
