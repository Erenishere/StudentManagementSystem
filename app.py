import os
import sqlite3
from flask import Flask, render_template, request, redirect, url_for, abort


def create_app(database=None):
    app = Flask(__name__)
    app.config['DATABASE'] = database or os.getenv('DATABASE', 'students.db')
    with sqlite3.connect(app.config['DATABASE']) as db:
        db.execute('CREATE TABLE IF NOT EXISTS students (id INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT NOT NULL, program TEXT NOT NULL)')

    @app.get('/')
    def index():
        with sqlite3.connect(app.config['DATABASE']) as db:
            students = db.execute('SELECT * FROM students ORDER BY id').fetchall()
        return render_template('index.html', students=students, version=os.getenv('APP_VERSION', '1.0'))

    @app.post('/add')
    def add():
        values = tuple(request.form.get(k, '').strip() for k in ('name', 'email', 'program'))
        if not all(values):
            abort(400)
        with sqlite3.connect(app.config['DATABASE']) as db:
            db.execute('INSERT INTO students(name,email,program) VALUES (?,?,?)', values)
        return redirect(url_for('index'))

    @app.post('/update/<int:student_id>')
    def update(student_id):
        values = tuple(request.form.get(k, '').strip() for k in ('name', 'email', 'program'))
        if not all(values):
            abort(400)
        with sqlite3.connect(app.config['DATABASE']) as db:
            if not db.execute('UPDATE students SET name=?,email=?,program=? WHERE id=?', (*values, student_id)).rowcount:
                abort(404)
        return redirect(url_for('index'))

    @app.post('/delete/<int:student_id>')
    def delete(student_id):
        with sqlite3.connect(app.config['DATABASE']) as db:
            if not db.execute('DELETE FROM students WHERE id=?', (student_id,)).rowcount:
                abort(404)
        return redirect(url_for('index'))

    @app.get('/health')
    def health():
        return {'status': 'ok'}

    return app
