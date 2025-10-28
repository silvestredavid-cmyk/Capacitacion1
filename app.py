from flask import Flask, redirect, url_for
from cursos.routes import cursos_bp
from estudiantes.routes import estudiantes_bp
from inscripciones.routes import inscripciones_bp

app = Flask(__name__)
app.secret_key = "UnaClaveSecreta"

# Registrar blueprints
app.register_blueprint(cursos_bp)
app.register_blueprint(estudiantes_bp)
app.register_blueprint(inscripciones_bp)

@app.route('/')
def index():
    return redirect(url_for('estudiantes.lista_estudiantes'))

if __name__ == '__main__':
    app.run(debug=True)
