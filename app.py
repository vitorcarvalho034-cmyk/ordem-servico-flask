
from flask import Flask, render_template, request, redirect, url_for
import sqlite3
from datetime import datetime
import os

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('os.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS ordens (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            data TEXT,
            solicitante TEXT,
            departamento TEXT,
            equipamento TEXT,
            problema TEXT,
            tipo TEXT,
            tecnico TEXT,
            status TEXT,
            data_conclusao TEXT,
            solucao TEXT
        )
    ''')
    conn.commit()
    conn.close()

init_db()

@app.route('/')
def index():
    conn = sqlite3.connect('os.db')
    c = conn.cursor()
    c.execute('SELECT * FROM ordens')
    ordens = c.fetchall()
    conn.close()
    return render_template('index.html', ordens=ordens)

@app.route('/nova', methods=['GET', 'POST'])
def nova_os():
    if request.method == 'POST':
        data = datetime.now().strftime('%Y-%m-%d')
        solicitante = request.form['solicitante']
        departamento = request.form['departamento']
        equipamento = request.form['equipamento']
        problema = request.form['problema']
        tipo = request.form['tipo']
        tecnico = request.form['tecnico']
        status = "Aberta"
        conn = sqlite3.connect('os.db')
        c = conn.cursor()
        c.execute('''
            INSERT INTO ordens (data, solicitante, departamento, equipamento, problema, tipo, tecnico, status)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (data, solicitante, departamento, equipamento, problema, tipo, tecnico, status))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    return render_template('nova_os.html')

@app.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar_os(id):
    conn = sqlite3.connect('os.db')
    c = conn.cursor()
    if request.method == 'POST':
        status = request.form['status']
        solucao = request.form['solucao']
        data_conclusao = datetime.now().strftime('%Y-%m-%d') if status == 'Concluída' else None
        c.execute('''
            UPDATE ordens
            SET status=?, solucao=?, data_conclusao=?
            WHERE id=?
        ''', (status, solucao, data_conclusao, id))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    c.execute('SELECT * FROM ordens WHERE id=?', (id,))
    ordem = c.fetchone()
    conn.close()
    return render_template('editar_os.html', ordem=ordem)

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
