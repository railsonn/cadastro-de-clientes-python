import sqlite3

conexao = sqlite3.connect("clientes.db")
cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS clientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    email TEXT NOT NULL,
    telefone TEXT NOT NULL,
    cidade TEXT NOT NULL
)
""")


def cadastrar():
  nome = input("Digite o nome do cliente: ")
  email = input("Digite o email do cliente: ")
  telefone = input("Digite o telefone do cliente: ")
  cidade = input("Digite a cidade do cliente: ")

  cursor.execute(
    "INSERT INTO clientes VALUES"
    (default, nome, email, telefone, cidade)
  )
  conexao.commit()
  print("Cliente cadastrado com sucesso!")

