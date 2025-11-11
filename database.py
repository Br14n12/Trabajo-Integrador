import sqlite3

def get_db():
    return sqlite3.connect("campus.db")

def create_tables():
    conn = get_db()
    cursor = conn.cursor()

    # TABLA PERSONAS
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS personas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            apellido TEXT NOT NULL,
            email TEXT NOT NULL
        )
    """)

    # TABLA PROFESORES
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS profesores (
            persona_id INTEGER,
            cuil TEXT NOT NULL,
            fecha_ingreso TEXT NOT NULL,
            FOREIGN KEY(persona_id) REFERENCES personas(id)
        )
    """)

    # TABLA ESTUDIANTES
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS estudiantes (
            persona_id INTEGER,
            legajo TEXT NOT NULL,
            dni TEXT NOT NULL,
            FOREIGN KEY(persona_id) REFERENCES personas(id)
        )
    """)

    # TABLA ASIGNATURAS
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS asignaturas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL
        )
    """)

    # TABLA MODULOS
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS modulos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            asignatura_id INTEGER,
            FOREIGN KEY(asignatura_id) REFERENCES asignaturas(id)
        )
    """)

    # TABLA CARRERAS

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS carreras (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL
        )
    """)

    # UNION DE ASIGNATURA A CARRERAS

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS carrera_asignatura (
            carrera_id INTEGER,
            asignatura_id INTEGER,
            FOREIGN KEY(carrera_id) REFERENCES carreras(id),
            FOREIGN KEY(asignatura_id) REFERENCES asignaturas(id)
        )
    """)

    # PUNTOS EXTRAS

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS asignatura_prof_est (
            asignatura_id INTEGER,
            profesor_id INTEGER,
            estudiante_id INTEGER,
            FOREIGN KEY(asignatura_id) REFERENCES asignaturas(id),
            FOREIGN KEY(profesor_id) REFERENCES profesores(persona_id),
            FOREIGN KEY(estudiante_id) REFERENCES estudiantes(persona_id)
        )
    """)

    # PANDAS

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS estadisticas_laborales (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            descripcion TEXT NOT NULL,
            cantidad INTEGER NOT NULL
        )
    """)

    conn.commit()
    conn.close()