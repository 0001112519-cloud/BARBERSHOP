from flask import Flask, render_template, request, redirect, jsonify
import sqlite3

app = Flask(__name__)

# Função para conectar ao banco
def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

# Criar tabela se não existir
def init_db():
    conn = get_db_connection()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS appointments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            client_name TEXT NOT NULL,
            date TEXT NOT NULL,
            time TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def consulta(query, args):
    conn = get_db_connection()
    appointments = conn.execute(query).fetchall()
    print(type(appointments))
    conn.close()
    return appointments

@app.route('/api/listar', methods=['GET'])
def api_lista():
    appointments = consulta("SELECT * FROM appointments;", [])
    dados_como_dict = [dict(linha) for linha in appointments]
    return jsonify(dados_como_dict)

@app.route('/')
def index():
    appointments = consulta('SELECT * FROM appointments', [])
    return render_template('index.html', appointments=appointments)
    
@app.route('/api/Adicionar', methods=['GET'])
def api_add():
    appointments = adicionar("SELECT * FROM appointments;",[])
    return jsonify(appointments)   

@app.route('/add', methods=('GET', 'POST'))
def add():
    if request.method == 'POST':
        client_name = request.form['client_name']
        date = request.form['date']
        time = request.form['time']

        conn = get_db_connection()
        conn.execute('INSERT INTO appointments (client_name, date, time) VALUES (?, ?, ?)',
                     (client_name, date, time))
        conn.commit()
        conn.close()
        return redirect('/')
    return render_template('add.html')

@app.route('/deletar/<int:id>', methods=['DELETE'])
def api_delete(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM appointments WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return jsonify('/')

@app.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM appointments WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect('/')

@app.route('/editar/<int:id>', methods=['PUT'])
def api_edit(id):
    conn = get_db_connection()
    appointment = conn.execute('SELECT * FROM appointments WHERE id = ?', (id,)).fetchone()

    if request.method == 'POST':
        client_name = request.form['client_name']
        date = request.form['date']
        time = request.form['time']

        conn.execute('UPDATE appointments SET client_name = ?, date = ?, time = ? WHERE id = ?',
                     (client_name, date, time, id))
        conn.commit()
        conn.close()
        return jsonify('Atualizado com sucesso')


@app.route('/edit/<int:id>', methods=('GET', 'POST'))
def edit(id):
    conn = get_db_connection()
    appointment = conn.execute('SELECT * FROM appointments WHERE id = ?', (id,)).fetchone()

    if request.method == 'POST':
        client_name = request.form['client_name']
        date = request.form['date']
        time = request.form['time']

        conn.execute('UPDATE appointments SET client_name = ?, date = ?, time = ? WHERE id = ?',
                     (client_name, date, time, id))
        conn.commit()
        conn.close()
        return redirect('/')

    conn.close()
    return render_template('edit.html', appointment=appointment)

if __name__ == '__main__':
    init_db()
    app.run(debug=True)

