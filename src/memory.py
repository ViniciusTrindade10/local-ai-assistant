import sqlite3
from pathlib import Path


DB_PATH = Path(__file__).parent.parent / "memory.db"


def conectar():
    return sqlite3.connect(DB_PATH)


def criar_banco():
    with conectar() as conexao:
        conexao.execute("""
            CREATE TABLE IF NOT EXISTS mensagens (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                role TEXT NOT NULL,
                content TEXT NOT NULL
            )
        """)


def salvar_mensagem(role, content):
    with conectar() as conexao:
        conexao.execute(
            "INSERT INTO mensagens (role, content) VALUES (?, ?)",
            (role, content)
        )


def carregar_historico():
    with conectar() as conexao:
        cursor = conexao.execute(
            "SELECT role, content FROM mensagens ORDER BY id"
        )

        return [
            {
                "role": role,
                "content": content
            }
            for role, content in cursor.fetchall()
        ]