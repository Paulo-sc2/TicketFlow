from flask import Flask, render_template, request, redirect
import sqlite3

print("APP INICIADO")

app = Flask(__name__)

# CRIAR BANCO E TABELA


def init_db():

    conn = sqlite3.connect(
        r'C:\Users\pures\OneDrive\Documentos\TicketFlow\database.db')
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chamados (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            descricao TEXT NOT NULL,
            prioridade TEXT NOT NULL,
            status TEXT DEFAULT 'Aberto'
        )
    """)

    conn.commit()
    conn.close()

# ROTA PRINCIPAL


@app.route('/')
def home():

    conn = sqlite3.connect(
        r'C:\Users\pures\OneDrive\Documentos\TicketFlow\database.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM chamados")
    chamados = cursor.fetchall()

    conn.close()

    return render_template('index.html', chamados=chamados)

# CRIAR CHAMADO


@app.route('/criar', methods=['POST'])
def criar():

    titulo = request.form['titulo']
    descricao = request.form['descricao']
    prioridade = request.form['prioridade']

    conn = sqlite3.connect(
        r'C:\Users\pures\OneDrive\Documentos\TicketFlow\database.db')
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO chamados (titulo, descricao, prioridade)
        VALUES (?, ?, ?)
    """, (titulo, descricao, prioridade))

    conn.commit()
    conn.close()

    return redirect('/')

# EXECUTA A CRIAÇÃO DO BANCO


def init_db():

    print("CRIANDO BANCO...")

    conn = sqlite3.connect(
        r'C:\Users\pures\OneDrive\Documentos\TicketFlow\database.db')
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chamados (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            descricao TEXT NOT NULL,
            prioridade TEXT NOT NULL,
            status TEXT DEFAULT 'Aberto'
        )
    """)

    conn.commit()
    conn.close()

    print("BANCO CRIADO")


# EXECUTA A CRIAÇÃO DO BANCO
init_db()

# INICIAR SERVIDOR
if __name__ == '__main__':
    app.run(debug=True)
