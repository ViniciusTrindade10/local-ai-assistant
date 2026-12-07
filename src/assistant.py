try:
    from .config import SYSTEM_PROMPT
    from .llm import conversar
    from .memory import (
        criar_banco,
        salvar_mensagem,
        carregar_historico,
        carregar_memorias,
        salvar_memoria,
        limpar_historico,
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
        limpar_historico,
    )
    from memory_extractor import extrair_memoria


class Assistant:
    def __init__(self):
        criar_banco()

        self._recriar_contexto(
            incluir_historico=True
        )

    def _montar_contexto_sistema(self):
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

        return contexto_sistema

    def _recriar_contexto(
        self,
        incluir_historico=False
    ):
        contexto_sistema = self._montar_contexto_sistema()

        self.historico = [
            {
                "role": "system",
                "content": contexto_sistema
            }
        ]

        if incluir_historico:
            self.historico.extend(
                carregar_historico()
            )

    def nova_conversa(self):
        limpar_historico()

        self._recriar_contexto(
            incluir_historico=False
        )

    def responder(self, mensagem):
        mensagem = mensagem.strip()

        if not mensagem:
            return ""

        try:
            memoria_extraida = extrair_memoria(mensagem)

            if memoria_extraida["memorizar"]:
                salvar_memoria(
                    memoria_extraida["chave"],
                    memoria_extraida["valor"]
                )

        except Exception as erro:
            print(
                f"[Aviso: memória não processada: {erro}]"
            )

        self.historico.append({
            "role": "user",
            "content": mensagem
        })

        try:
            resposta = conversar(
                self.historico
            )

        except ConnectionError:
            self.historico.pop()
            raise

        self.historico.append({
            "role": "assistant",
            "content": resposta
        })

        salvar_mensagem(
            "user",
            mensagem
        )

        salvar_mensagem(
            "assistant",
            resposta
        )

        return resposta