from config import SYSTEM_PROMPT
from llm import conversar
from memory import (
    criar_banco,
    salvar_mensagem,
    carregar_historico,
    carregar_memorias,
    salvar_memoria,
)
from memory_extractor import extrair_memoria


# Inicializa o banco de dados.
criar_banco()


# Carrega as memórias de longo prazo.
memorias = carregar_memorias()

memorias_texto = "\n".join(
    f"- {chave}: {valor}"
    for chave, valor in memorias.items()
)


# Monta o contexto principal da IA.
contexto_sistema = SYSTEM_PROMPT

if memorias_texto:
    contexto_sistema += f"""

Memórias de longo prazo sobre o usuário:
{memorias_texto}

Use essas memórias somente quando forem relevantes para a conversa.
"""


# Inicia o histórico com as instruções do sistema.
historico = [
    {
        "role": "system",
        "content": contexto_sistema
    }
]


# Adiciona somente o histórico recente.
historico.extend(carregar_historico())


print("IA iniciada!")
print("Digite 'sair' para encerrar.\n")


while True:
    mensagem = input("Você: ").strip()

    if mensagem.lower() == "sair":
        print("IA: Até mais!")
        break

    if not mensagem:
        continue

    # Analisa se a mensagem contém algo útil
    # para a memória de longo prazo.
    try:
        memoria_extraida = extrair_memoria(mensagem)

        if memoria_extraida["memorizar"]:
            salvar_memoria(
                memoria_extraida["chave"],
                memoria_extraida["valor"]
            )

            print(
                f"[Memória salva: "
                f"{memoria_extraida['chave']} = "
                f"{memoria_extraida['valor']}]"
            )

    except Exception as erro:
        # Uma falha na memória não deve derrubar o chat.
        print(
            f"[Aviso: memória não processada: {erro}]"
        )

    # Coloca a nova mensagem no contexto atual.
    historico.append({
        "role": "user",
        "content": mensagem
    })

    # Envia o histórico ao LLM.
    try:
        print("IA: pensando...")

        resposta_ia = conversar(historico)

    except ConnectionError as erro:
        # Remove a mensagem que não pôde ser processada.
        historico.pop()

        print(f"\nErro: {erro}\n")
        continue

    # Adiciona a resposta à conversa atual.
    historico.append({
        "role": "assistant",
        "content": resposta_ia
    })

    # Persiste a conversa no SQLite.
    salvar_mensagem(
        "user",
        mensagem
    )

    salvar_mensagem(
        "assistant",
        resposta_ia
    )

    print(f"\nIA: {resposta_ia}\n")