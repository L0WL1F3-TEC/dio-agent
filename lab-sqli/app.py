
import sqlite3

# Banco de dados local do laboratório
conexao = sqlite3.connect("laboratorio.db")
cursor = conexao.cursor()

# Criação da tabela de usuários fictícios
cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    usuario TEXT NOT NULL,
    senha TEXT NOT NULL
)
""")

# Usuário fictício para o teste
cursor.execute("""
INSERT INTO usuarios (usuario, senha)
SELECT 'aluno', 'senha123'
WHERE NOT EXISTS (
    SELECT 1 FROM usuarios WHERE usuario = 'aluno'
)
""")

conexao.commit()

# Entrada de dados
usuario = input("Usuário: ")
senha = input("Senha: ")

# CONSULTA SEGURA: utiliza parâmetros separados do comando SQL
consulta = """
SELECT * FROM usuarios
WHERE usuario = ? AND senha = ?
"""

cursor.execute(consulta, (usuario, senha))
resultado = cursor.fetchone()

if resultado:
    print("\nLogin realizado com sucesso!")
else:
    print("\nUsuário ou senha incorretos.")

conexao.close()
