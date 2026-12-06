import json
import urllib.error
import urllib.request

from config import MODEL, URL, SYSTEM_PROMPT
from memory import (
    criar_banco,
    salvar_mensagem,
    carregar_historico,
    carregar_memorias,
    salvar_memoria,
)

from memory_extractor import extrair_memoria

criar_banco()

memorias = carregar_memorias()

memorias_texto = "\n".join(
    f"- {chave}: {valor}"
    for chave, valor in memorias.items()
)

contexto_sistema = SYSTEM_PROMPT

if memorias_texto:
    contexto_sistema += f"""

Memórias de longo prazo sobre o usuário:
{memorias_texto}

Use essas memórias somente quando forem relevantes para a conversa.
"""

historico = [
    {
        "role": "system",
        "content": contexto_sistema
    }
]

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
        print(f"[Aviso: memória não processada: {erro}]")


    historico.append({
        "role": "user",
        "content": mensagem
    })

    dados = {
        "model": MODEL,
        "messages": historico,
        "stream": False
    }

    requisicao = urllib.request.Request(
        URL,
        data=json.dumps(dados).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        print("IA: pensando...")

        with urllib.request.urlopen(
            requisicao,
            timeout=180
        ) as resposta:
            resultado = json.loads(
                resposta.read().decode("utf-8")
            )

    except urllib.error.URLError as erro:
        historico.pop()
        print(f"\nErro ao conectar com o Ollama: {erro}\n")
        continue

    resposta_ia = resultado["message"]["content"]

    historico.append({
        "role": "assistant",
        "content": resposta_ia
    })

    salvar_mensagem("user", mensagem)
    salvar_mensagem("assistant", resposta_ia)

    print(f"\nIA: {resposta_ia}\n")