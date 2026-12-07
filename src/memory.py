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

        conexao.execute("""
            CREATE TABLE IF NOT EXISTS memorias (
                chave TEXT PRIMARY KEY,
                valor TEXT NOT NULL
            )
        """)


def salvar_mensagem(role, content):
    with conectar() as conexao:
        conexao.execute(
            """
            INSERT INTO mensagens (role, content)
            VALUES (?, ?)
            """,
            (role, content)
        )


def carregar_historico(limite=10):
    with conectar() as conexao:
        cursor = conexao.execute(
            """
            SELECT role, content
            FROM mensagens
            ORDER BY id DESC
            LIMIT ?
            """,
            (limite,)
        )

        mensagens = cursor.fetchall()

    mensagens.reverse()

    return [
        {
            "role": role,
            "content": content
        }
        for role, content in mensagens
    ]


def limpar_historico():
    with conectar() as conexao:
        conexao.execute(
            "DELETE FROM mensagens"
        )


def salvar_memoria(chave, valor):
    with conectar() as conexao:
        conexao.execute(
            """
            INSERT INTO memorias (chave, valor)
            VALUES (?, ?)
            ON CONFLICT(chave)
            DO UPDATE SET valor = excluded.valor
            """,
            (chave, valor)
        )


def carregar_memorias():
    with conectar() as conexao:
        cursor = conexao.execute(
            """
            SELECT chave, valor
            FROM memorias
            ORDER BY chave
            """
        )

        registros = cursor.fetchall()

    return {
        chave: valor
        for chave, valor in registros
    }