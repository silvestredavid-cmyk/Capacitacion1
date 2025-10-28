from flask import Blueprint, render_template, request, redirect, url_for, flash
from cursos.models import obtener_cursos, insertar_curso, obtener_curso, actualizar_curso, eliminar_curso

cursos_bp = Blueprint('cursos', __name__, url_prefix='/cursos')

@cursos_bp.route('/')
def lista_cursos():
    cursos = obtener_cursos()
    return render_template('cursos/lista.html', cursos=cursos)

@cursos_bp.route('/nuevo', methods=['GET', 'POST'])
def nuevo_curso():
    if request.method == 'POST':
        descripcion = request.form['descripcion']
        horas = request.form['horas']
        insertar_curso(descripcion, horas)
        flash('Curso agregado correctamente', 'success')
        return redirect(url_for('cursos.lista_cursos'))
    return render_template('cursos/form.html')

@cursos_bp.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar_curso(id):
    curso = obtener_curso(id)
    if request.method == 'POST':
        descripcion = request.form['descripcion']
        horas = request.form['horas']
        actualizar_curso(id, descripcion, horas)
        flash('Curso actualizado correctamente', 'success')
        return redirect(url_for('cursos.lista_cursos'))
    return render_template('cursos/form.html', curso=curso)

@cursos_bp.route('/eliminar/<int:id>')
def eliminar_curso_ruta(id):
    eliminar_curso(id)
    flash('Curso eliminado correctamente', 'success')
    return redirect(url_for('cursos.lista_cursos'))
