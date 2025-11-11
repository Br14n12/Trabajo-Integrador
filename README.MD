# 📚 Sistema de Gestión Académica

Proyecto desarrollado como Trabajo Final Integrador de la Diplomatura de Introducción a la Programación en Python.

# Descripción

Este sistema permite gestionar información académica de un campus educativo, incluyendo:

- Profesores
- Estudiantes
- Asignaturas
- Módulos
- Carreras
- Relaciones entre carreras y asignaturas
- Asignación de profesores y estudiantes a asignaturas
- Estadísticas generadas con Pandas

Se utiliza una interfaz web hecha con Flask y Bootstrap, y los datos se almacenan en SQLite.

---

# Funcionalidades principales (Requerimientos Funcionales)

- CRUD de profesores (con CUIL y fecha de ingreso)
- CRUD de estudiantes (con legajo y DNI)
- CRUD de asignaturas
- CRUD de módulos y relación con asignaturas
- CRUD de carreras y vinculación a asignaturas
- Consulta de asignaturas por carrera
- Consulta de módulos por asignatura
- Asignar profesores y estudiantes a asignaturas
- Ver asignaturas cursadas por un estudiante
- Ver estudiantes que cursan con un profesor en una materia
- Consultar qué profesor dicta una asignatura

# Estadísticas
- Uso de Pandas para contar:
  - profesores
  - estudiantes
  - carreras
  - asignaturas
- Se muestran en la pantalla de inicio en una tabla con estilo Bootstrap

---

# Tecnologías utilizadas

- Python 3.13
- Flask
- SQLite
- Jinja2
- Bootstrap
- Pandas

# Instalación y ejecución

1. Crear entorno virtual

python -m venv venv

2. Activación

Para windows:
venv\Scripts\activate

Para Linux:
source venv/bin/activate

3. Instalar dependencias

pip install flask pandas

4. Ejecutar aplicación

python app.py

5. Y luego ingresar desde el navegador

http://localhost:

---

# Base de datos utilizada

El sistema genera automáticamente campus.db con las siguientes tablas:

- personas
- profesores
- estudiantes
- asignaturas
- modulos
- carreras
- carrera_asignatura
- asignatura_prof_est
- estadisticas_laborales

---

# Estructura del proyecto

campus
│── app.py
│── database.py
│── campus.db (auto-generada)
│── templates/
│── static/
│── README.md

# Autor

Rondan Brian Exequiel & Romero Mateo Ramiro

Año: 2025

Diplomatura de Introducción a la Programación en Python.