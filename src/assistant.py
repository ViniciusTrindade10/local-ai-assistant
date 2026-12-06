try:
    from .config import SYSTEM_PROMPT
    from .llm import conversar
    from .memory import (
        criar_banco,
        salvar_mensagem,
        carregar_historico,
        carregar_memorias,
        salvar_memoria,
    )
    from .memory_extractor import extrair_memoria

except ImportError:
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


class Assistant:
    def __init__(self):
        criar_banco()

        # Recupera as memórias permanentes do usuário.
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

        # Contexto inicial enviado ao LLM.
        self.historico = [
            {
                "role": "system",
                "content": contexto_sistema
            }
        ]

        # Recupera apenas a conversa recente.
        self.historico.extend(
            carregar_historico()
        )

    def responder(self, mensagem):
        mensagem = mensagem.strip()

        if not mensagem:
            return ""

        # Verifica se existe uma informação pessoal
        # que merece ser armazenada.
        try:
            memoria_extraida = extrair_memoria(mensagem)

            if memoria_extraida["memorizar"]:
                salvar_memoria(
                    memoria_extraida["chave"],
                    memoria_extraida["valor"]
                )

        except Exception as erro:
            # Uma falha no sistema de memória
            # não deve derrubar a conversa.
            print(
                f"[Aviso: memória não processada: {erro}]"
            )

        # Adiciona a mensagem atual ao contexto.
        self.historico.append({
            "role": "user",
            "content": mensagem
        })

        try:
            # llm.py é responsável por conversar
            # com o Ollama.
            resposta = conversar(
                self.historico
            )

        except ConnectionError:
            # A requisição falhou.
            # Remove a mensagem adicionada anteriormente
            # para manter o histórico consistente.
            self.historico.pop()

            raise

        # Mantém a resposta no contexto desta execução.
        self.historico.append({
            "role": "assistant",
            "content": resposta
        })

        # Persiste usuário e resposta no SQLite.
        salvar_mensagem(
            "user",
            mensagem
        )

        salvar_mensagem(
            "assistant",
            resposta
        )

        return resposta