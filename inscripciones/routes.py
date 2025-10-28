from flask import Blueprint, render_template, request, redirect, url_for, flash
from inscripciones.models import obtener_inscripciones, insertar_inscripcion, eliminar_inscripcion
from estudiantes.models import obtener_estudiantes
from cursos.models import obtener_cursos

inscripciones_bp = Blueprint('inscripciones', __name__, url_prefix='/inscripciones')

@inscripciones_bp.route('/')
def lista_inscripciones():
    inscripciones = obtener_inscripciones()
    return render_template('inscripciones/lista.html', inscripciones=inscripciones)

@inscripciones_bp.route('/nuevo', methods=['GET', 'POST'])
def nueva_inscripcion():
    if request.method == 'POST':
        fecha = request.form['fecha']
        estudiante_id = request.form['estudiante_id']
        curso_id = request.form['curso_id']
        insertar_inscripcion(fecha, estudiante_id, curso_id)
        flash('Inscripción registrada', 'success')
        return redirect(url_for('inscripciones.lista_inscripciones'))

    estudiantes = obtener_estudiantes()
    cursos = obtener_cursos()
    return render_template('inscripciones/form.html', estudiantes=estudiantes, cursos=cursos)

@inscripciones_bp.route('/eliminar/<int:id>')
def eliminar_inscripcion_ruta(id):
    eliminar_inscripcion(id)
    flash('Inscripción eliminada', 'success')
    return redirect(url_for('inscripciones.lista_inscripciones'))
