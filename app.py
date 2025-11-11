from flask import Flask, render_template, request, redirect
from database import get_db, create_tables
import pandas as pd

app = Flask(__name__)

#@app.route("/")
#def index():
 #   return render_template("index.html")

# ---------- PROFESORES ----------

@app.route("/profesores")
def profesores():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT personas.id, nombre, apellido, email, cuil, fecha_ingreso
        FROM personas
        JOIN profesores ON personas.id = profesores.persona_id
    """)
    lista = cursor.fetchall()
    conn.close()
    return render_template("profesores.html", profesores=lista)

@app.route("/profesores/agregar", methods=["POST"])
def agregar_profesor():
    nombre = request.form["nombre"]
    apellido = request.form["apellido"]
    email = request.form["email"]
    cuil = request.form["cuil"]
    fecha = request.form["fecha_ingreso"]

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("INSERT INTO personas (nombre, apellido, email) VALUES (?, ?, ?)",
                   (nombre, apellido, email))
    persona_id = cursor.lastrowid

    cursor.execute("INSERT INTO profesores (persona_id, cuil, fecha_ingreso) VALUES (?, ?, ?)",
                   (persona_id, cuil, fecha))

    conn.commit()
    conn.close()
    return redirect("/profesores")

@app.route("/profesores/eliminar/<int:id>")
def eliminar_profesor(id):
    conn = get_db()
    cursor = conn.cursor()

    # si se borra la persona, también desaparece de profesores
    cursor.execute("DELETE FROM profesores WHERE persona_id = ?", (id,))
    cursor.execute("DELETE FROM personas WHERE id = ?", (id,))

    conn.commit()
    conn.close()
    return redirect("/profesores")

@app.route("/profesores/actualizar/<int:id>", methods=["POST"])
def actualizar_profesor(id):
    nombre = request.form["nombre"]
    apellido = request.form["apellido"]
    email = request.form["email"]
    cuil = request.form["cuil"]
    fecha = request.form["fecha_ingreso"]

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE personas SET nombre=?, apellido=?, email=? WHERE id=?
    """, (nombre, apellido, email, id))

    cursor.execute("""
        UPDATE profesores SET cuil=?, fecha_ingreso=? WHERE persona_id=?
    """, (cuil, fecha, id))

    conn.commit()
    conn.close()
    return redirect("/profesores")

@app.route("/profesores/editar/<int:id>")
def editar_profesor(id):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT personas.id, nombre, apellido, email, cuil, fecha_ingreso
        FROM personas
        JOIN profesores ON personas.id = profesores.persona_id
        WHERE personas.id = ?
    """, (id,))

    profesor = cursor.fetchone()
    conn.close()
    return render_template("editar_profesor.html", profesor=profesor)

# ---------- ESTUDIANTES ----------

@app.route("/estudiantes")
def estudiantes():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT personas.id, nombre, apellido, email, legajo, dni
        FROM personas
        JOIN estudiantes ON personas.id = estudiantes.persona_id
    """)
    lista = cursor.fetchall()
    conn.close()
    return render_template("estudiantes.html", estudiantes=lista)

@app.route("/estudiantes/agregar", methods=["POST"])
def agregar_estudiante():
    nombre = request.form["nombre"]
    apellido = request.form["apellido"]
    email = request.form["email"]
    legajo = request.form["legajo"]
    dni = request.form["dni"]

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("INSERT INTO personas (nombre, apellido, email) VALUES (?, ?, ?)",
                   (nombre, apellido, email))
    persona_id = cursor.lastrowid

    cursor.execute("INSERT INTO estudiantes (persona_id, legajo, dni) VALUES (?, ?, ?)",
                   (persona_id, legajo, dni))

    conn.commit()
    conn.close()
    return redirect("/estudiantes")

@app.route("/estudiantes/eliminar/<int:id>")
def eliminar_estudiante(id):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM estudiantes WHERE persona_id = ?", (id,))
    cursor.execute("DELETE FROM personas WHERE id = ?", (id,))

    conn.commit()
    conn.close()
    return redirect("/estudiantes")

@app.route("/estudiantes/editar/<int:id>")
def editar_estudiante(id):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT personas.id, nombre, apellido, email, legajo, dni
        FROM personas
        JOIN estudiantes ON personas.id = estudiantes.persona_id
        WHERE personas.id = ?
    """, (id,))

    estudiante = cursor.fetchone()
    conn.close()
    return render_template("editar_estudiante.html", estudiante=estudiante)

@app.route("/estudiantes/actualizar/<int:id>", methods=["POST"])
def actualizar_estudiante(id):
    nombre = request.form["nombre"]
    apellido = request.form["apellido"]
    email = request.form["email"]
    legajo = request.form["legajo"]
    dni = request.form["dni"]

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE personas SET nombre=?, apellido=?, email=? WHERE id=?
    """, (nombre, apellido, email, id))

    cursor.execute("""
        UPDATE estudiantes SET legajo=?, dni=? WHERE persona_id=?
    """, (legajo, dni, id))

    conn.commit()
    conn.close()
    return redirect("/estudiantes")

# ---------- ASIGNATURAS ----------

@app.route("/asignaturas")
def asignaturas():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM asignaturas")
    lista = cursor.fetchall()
    conn.close()
    return render_template("asignaturas.html", asignaturas=lista)

@app.route("/asignaturas/agregar", methods=["POST"])
def agregar_asignatura():
    nombre = request.form["nombre"]

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO asignaturas (nombre) VALUES (?)", (nombre,))
    conn.commit()
    conn.close()
    return redirect("/asignaturas")

@app.route("/asignaturas/eliminar/<int:id>")
def eliminar_asignatura(id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM asignaturas WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect("/asignaturas")

@app.route("/asignaturas/editar/<int:id>")
def editar_asignatura(id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM asignaturas WHERE id = ?", (id,))
    asignatura = cursor.fetchone()
    conn.close()
    return render_template("editar_asignatura.html", asignatura=asignatura)

@app.route("/asignaturas/actualizar/<int:id>", methods=["POST"])
def actualizar_asignatura(id):
    nombre = request.form["nombre"]

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("UPDATE asignaturas SET nombre=? WHERE id=?", (nombre, id))
    conn.commit()
    conn.close()
    return redirect("/asignaturas")

# ---------- MODULOS ----------

@app.route("/modulos")
def modulos():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT modulos.id, modulos.nombre, asignaturas.nombre
        FROM modulos
        JOIN asignaturas ON modulos.asignatura_id = asignaturas.id
    """)
    lista = cursor.fetchall()

    cursor.execute("SELECT id, nombre FROM asignaturas")
    asignaturas = cursor.fetchall()

    conn.close()
    return render_template("modulos.html", modulos=lista, asignaturas=asignaturas)

@app.route("/modulos/agregar", methods=["POST"])
def agregar_modulo():
    nombre = request.form["nombre"]
    asignatura_id = request.form["asignatura_id"]

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO modulos (nombre, asignatura_id) VALUES (?, ?)", (nombre, asignatura_id))
    conn.commit()
    conn.close()
    return redirect("/modulos")

@app.route("/modulos/eliminar/<int:id>")
def eliminar_modulo(id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM modulos WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect("/modulos")

@app.route("/modulos/editar/<int:id>")
def editar_modulo(id):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, nombre, asignatura_id
        FROM modulos WHERE id = ?
    """, (id,))
    modulo = cursor.fetchone()

    cursor.execute("SELECT id, nombre FROM asignaturas")
    asignaturas = cursor.fetchall()

    conn.close()
    return render_template("editar_modulo.html", modulo=modulo, asignaturas=asignaturas)

@app.route("/modulos/actualizar/<int:id>", methods=["POST"])
def actualizar_modulo(id):
    nombre = request.form["nombre"]
    asignatura_id = request.form["asignatura_id"]

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE modulos SET nombre=?, asignatura_id=? WHERE id=?
    """, (nombre, asignatura_id, id))
    conn.commit()
    conn.close()
    return redirect("/modulos")

# ---------- CARRERAS ----------

@app.route("/carreras")
def carreras():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM carreras")
    lista = cursor.fetchall()
    conn.close()
    return render_template("carreras.html", carreras=lista)

@app.route("/carreras/agregar", methods=["POST"])
def agregar_carrera():
    nombre = request.form["nombre"]

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO carreras (nombre) VALUES (?)", (nombre,))
    conn.commit()
    conn.close()
    return redirect("/carreras")

@app.route("/carreras/eliminar/<int:id>")
def eliminar_carrera(id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM carreras WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect("/carreras")

@app.route("/carreras/editar/<int:id>")
def editar_carrera(id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM carreras WHERE id = ?", (id,))
    carrera = cursor.fetchone()
    conn.close()
    return render_template("editar_carrera.html", carrera=carrera)

@app.route("/carreras/actualizar/<int:id>", methods=["POST"])
def actualizar_carrera(id):
    nombre = request.form["nombre"]

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("UPDATE carreras SET nombre=? WHERE id=?", (nombre, id))
    conn.commit()
    conn.close()
    return redirect("/carreras")

# ---------- UNION CARRERAS A ASIGNATURA ----------

@app.route("/carreras/asignaturas/<int:id>")
def asignaturas_carrera(id):
    conn = get_db()
    cursor = conn.cursor()

    # Obtener carrera
    cursor.execute("SELECT * FROM carreras WHERE id = ?", (id,))
    carrera = cursor.fetchone()

    # Asignaturas existentes en esta carrera
    cursor.execute("""
        SELECT asignaturas.id, asignaturas.nombre
        FROM carrera_asignatura
        JOIN asignaturas ON carrera_asignatura.asignatura_id = asignaturas.id
        WHERE carrera_asignatura.carrera_id = ?
    """, (id,))
    asignaturas_carrera = cursor.fetchall()

    # Asignaturas disponibles para agregar
    cursor.execute("SELECT id, nombre FROM asignaturas")
    todas_asignaturas = cursor.fetchall()

    conn.close()
    return render_template("carrera_asignaturas.html",
                           carrera=carrera,
                           asignaturas_carrera=asignaturas_carrera,
                           todas_asignaturas=todas_asignaturas)

@app.route("/carreras/asignar/<int:id>", methods=["POST"])
def asignar_asignatura(id):
    asignatura_id = request.form["asignatura_id"]

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO carrera_asignatura (carrera_id, asignatura_id) VALUES (?, ?)",
                   (id, asignatura_id))
    conn.commit()
    conn.close()
    return redirect(f"/carreras/asignaturas/{id}")

# PUNTOS EXTRAS

@app.route("/asignaturas/asignar/<int:id>")
def asignar_personas(id):
    conn = get_db()
    cursor = conn.cursor()

    # Obtener datos de la asignatura
    cursor.execute("SELECT * FROM asignaturas WHERE id = ?", (id,))
    asignatura = cursor.fetchone()

    # Todos los profesores
    cursor.execute("""
        SELECT personas.id, nombre, apellido FROM personas
        JOIN profesores ON personas.id = profesores.persona_id
    """)
    profesores = cursor.fetchall()

    # Profesores ya asignados a esta asignatura
    cursor.execute("""
        SELECT persona_id FROM profesores
        JOIN asignatura_prof_est ON profesores.persona_id = asignatura_prof_est.profesor_id
        WHERE asignatura_prof_est.asignatura_id = ?
    """, (id,))
    profes_asignados = [p[0] for p in cursor.fetchall()]

    # Todos los estudiantes
    cursor.execute("""
        SELECT personas.id, nombre, apellido FROM personas
        JOIN estudiantes ON personas.id = estudiantes.persona_id
    """)
    estudiantes = cursor.fetchall()

    # Estudiantes ya asignados
    cursor.execute("""
        SELECT persona_id FROM estudiantes
        JOIN asignatura_prof_est ON estudiantes.persona_id = asignatura_prof_est.estudiante_id
        WHERE asignatura_prof_est.asignatura_id = ?
    """, (id,))
    est_asignados = [e[0] for e in cursor.fetchall()]

    conn.close()
    return render_template("asignar_asignatura.html",
                           asignatura=asignatura,
                           profesores=profesores,
                           profes_asignados=profes_asignados,
                           estudiantes=estudiantes,
                           est_asignados=est_asignados)

@app.route("/asignaturas/asignar/profesor/<int:id>", methods=["POST"])
def asignar_profesor(id):
    profesor_id = request.form["profesor_id"]

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO asignatura_prof_est (asignatura_id, profesor_id, estudiante_id)
        VALUES (?, ?, NULL)
    """, (id, profesor_id))
    conn.commit()
    conn.close()
    return redirect(f"/asignaturas/asignar/{id}")

@app.route("/asignaturas/asignar/estudiante/<int:id>", methods=["POST"])
def asignar_estudiante(id):
    estudiante_id = request.form["estudiante_id"]

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO asignatura_prof_est (asignatura_id, profesor_id, estudiante_id)
        VALUES (?, NULL, ?)
    """, (id, estudiante_id))
    conn.commit()
    conn.close()
    return redirect(f"/asignaturas/asignar/{id}")

#

@app.route("/estudiantes/asignaturas/<int:id>")
def asignaturas_estudiante(id):
    conn = get_db()
    cursor = conn.cursor()

    # Datos del estudiante
    cursor.execute("""
        SELECT nombre, apellido
        FROM personas
        WHERE id = ?
    """, (id,))
    persona = cursor.fetchone()

    # Asignaturas que cursa
    cursor.execute("""
        SELECT asignaturas.id, asignaturas.nombre
        FROM asignatura_prof_est
        JOIN asignaturas ON asignatura_prof_est.asignatura_id = asignaturas.id
        WHERE estudiante_id = ?
    """, (id,))
    asignaturas = cursor.fetchall()

    conn.close()
    return render_template("asignaturas_estudiante.html",
                           estudiante_id=id,
                           persona=persona,
                           asignaturas=asignaturas)

@app.route("/asignaturas/profesores/<int:id>")
def profesores_asignatura(id):
    conn = get_db()
    cursor = conn.cursor()

    # Datos de la asignatura
    cursor.execute("SELECT nombre FROM asignaturas WHERE id = ?", (id,))
    asignatura = cursor.fetchone()

    # Profesores asignados
    cursor.execute("""
        SELECT personas.nombre, personas.apellido
        FROM asignatura_prof_est
        JOIN profesores ON asignatura_prof_est.profesor_id = profesores.persona_id
        JOIN personas ON profesores.persona_id = personas.id
        WHERE asignatura_prof_est.asignatura_id = ?
    """, (id,))
    profesores = cursor.fetchall()

    conn.close()
    return render_template("profesores_asignatura.html",
                           asignatura=asignatura,
                           profesores=profesores)

#

@app.route("/asignaturas/estudiantes/<int:id>")
def estudiantes_por_asignatura(id):
    conn = get_db()
    cursor = conn.cursor()

    # Asignatura
    cursor.execute("SELECT nombre FROM asignaturas WHERE id = ?", (id,))
    asignatura = cursor.fetchone()

    # Profesores que dictan esa asignatura
    cursor.execute("""
        SELECT personas.id, nombre, apellido
        FROM asignatura_prof_est
        JOIN profesores ON asignatura_prof_est.profesor_id = profesores.persona_id
        JOIN personas ON profesores.persona_id = personas.id
        WHERE asignatura_id = ?
    """, (id,))
    profesores = cursor.fetchall()

    conn.close()
    return render_template("asignatura_profesores.html", asignatura_id=id, asignatura=asignatura, profesores=profesores)

@app.route("/asignaturas/estudiantes/<int:asig_id>/<int:prof_id>")
def estudiantes_con_profesor(asig_id, prof_id):
    conn = get_db()
    cursor = conn.cursor()

    # Asignatura
    cursor.execute("SELECT nombre FROM asignaturas WHERE id = ?", (asig_id,))
    asignatura = cursor.fetchone()

    # Profesor
    cursor.execute("""
        SELECT nombre, apellido FROM personas WHERE id = ?
    """, (prof_id,))
    profesor = cursor.fetchone()

    # Estudiantes cursando con ese profesor
    cursor.execute("""
        SELECT personas.nombre, personas.apellido
        FROM asignatura_prof_est
        JOIN estudiantes ON asignatura_prof_est.estudiante_id = estudiantes.persona_id
        JOIN personas ON estudiantes.persona_id = personas.id
        WHERE asignatura_id = ? AND profesor_id = ?
    """, (asig_id, prof_id))
    estudiantes = cursor.fetchall()

    conn.close()
    return render_template("estudiantes_con_profesor.html",
                           asignatura=asignatura,
                           profesor=profesor,
                           estudiantes=estudiantes)

# PANDAS

def actualizar_estadisticas():
    conn = get_db()
    cursor = conn.cursor()

    # Borrar estadísticas viejas
    cursor.execute("DELETE FROM estadisticas_laborales")

    # Contar profesores
    cursor.execute("SELECT COUNT(*) FROM profesores")
    total_prof = cursor.fetchone()[0]

    # Contar estudiantes
    cursor.execute("SELECT COUNT(*) FROM estudiantes")
    total_est = cursor.fetchone()[0]

    # Contar asignaturas
    cursor.execute("SELECT COUNT(*) FROM asignaturas")
    total_asig = cursor.fetchone()[0]

    # Contar carreras
    cursor.execute("SELECT COUNT(*) FROM carreras")
    total_carr = cursor.fetchone()[0]

    # Insertar datos en tabla
    cursor.executemany("""
        INSERT INTO estadisticas_laborales (descripcion, cantidad) VALUES (?, ?)
    """, [
        ("Profesores registrados", total_prof),
        ("Estudiantes registrados", total_est),
        ("Asignaturas cargadas", total_asig),
        ("Carreras disponibles", total_carr)
    ])

    conn.commit()
    conn.close()

@app.route("/")
def inicio():
    actualizar_estadisticas()

    conn = get_db()
    df = pd.read_sql_query("SELECT * FROM estadisticas_laborales", conn)
    conn.close()

    # 👉 Ocultar columna id
    if "id" in df.columns:
        df = df.drop(columns=["id"])

    tabla_html = df.to_html(classes="table table-bordered", index=False)

    return render_template("inicio.html", tabla_html=tabla_html)

if __name__ == "__main__":
    create_tables()
    app.run(debug=True)