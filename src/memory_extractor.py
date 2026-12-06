import json
import urllib.request

try:
    from .config import MODEL, URL
except ImportError:
    from config import MODEL, URL


MEMORY_SCHEMA = {
    "type": "object",
    "properties": {
        "memorizar": {
            "type": "boolean"
        },
        "chave": {
            "type": "string"
        },
        "valor": {
            "type": "string"
        }
    },
    "required": [
        "memorizar",
        "chave",
        "valor"
    ]
}


def extrair_memoria(mensagem):
    prompt = f"""
Você é um extrator de memória para um assistente pessoal.

Sua única tarefa é analisar a mensagem do usuário e decidir
se existe uma informação pessoal duradoura que seria útil
lembrar em conversas futuras.

MEMORIZE quando o usuário afirmar informações pessoais como:
- nome
- idade
- profissão
- curso ou área de estudo
- preferências e favoritos
- hobbies e interesses
- objetivos duradouros
- tecnologias de que gosta
- informações pessoais úteis no futuro

NÃO MEMORIZE:
- perguntas
- cumprimentos
- comandos
- pedidos temporários
- dúvidas técnicas
- informações que não descrevem o usuário

Exemplos:

Mensagem: "Meu nome é Vinicius"
Resultado:
memorizar = true
chave = "nome"
valor = "Vinicius"

Mensagem: "Meu jogo favorito é Minecraft"
Resultado:
memorizar = true
chave = "jogo_favorito"
valor = "Minecraft"

Mensagem: "Faço Engenharia de Software"
Resultado:
memorizar = true
chave = "curso"
valor = "Engenharia de Software"

Mensagem: "Eu gosto de programar em Python"
Resultado:
memorizar = true
chave = "linguagem_programacao_preferida"
valor = "Python"

Mensagem: "Quanto é 2 + 2?"
Resultado:
memorizar = false
chave = ""
valor = ""

Mensagem: "Explique árvore binária"
Resultado:
memorizar = false
chave = ""
valor = ""

Regras:
- Não invente informações.
- Extraia apenas informações explicitamente presentes na mensagem.
- Use uma chave curta em snake_case.
- Se nada for adequado para memória, use memorizar=false.
- Quando memorizar=false, chave e valor devem ser strings vazias.

A resposta deve seguir esta estrutura JSON:

{{
    "memorizar": true,
    "chave": "nome_da_chave",
    "valor": "valor_extraido"
}}

ou, quando não houver memória:

{{
    "memorizar": false,
    "chave": "",
    "valor": ""
}}

Mensagem real do usuário:
"{mensagem}"
"""

    dados = {
        "model": MODEL,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "stream": False,
        "format": MEMORY_SCHEMA
    }

    requisicao = urllib.request.Request(
        URL,
        data=json.dumps(dados).encode("utf-8"),
        headers={
            "Content-Type": "application/json"
        },
        method="POST"
    )

    with urllib.request.urlopen(
        requisicao,
        timeout=180
    ) as resposta:
        resultado = json.loads(
            resposta.read().decode("utf-8")
        )

    memoria = json.loads(
        resultado["message"]["content"]
    )

    return memoria