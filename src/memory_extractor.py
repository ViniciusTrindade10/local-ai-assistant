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
    ],
    "additionalProperties": False
}


def extrair_memoria(mensagem):
    prompt = f"""
Você é um sistema de extração de memória para um assistente pessoal.

Analise SOMENTE a mensagem fornecida.

Sua tarefa é identificar informações pessoais explícitas e duradouras
sobre o usuário que possam ser úteis em conversas futuras.

MEMORIZE afirmações pessoais sobre:

- nome
- idade
- localização
- profissão
- trabalho
- curso
- área de estudo
- objetivos
- hobbies
- interesses
- preferências
- coisas favoritas

Uma preferência pode ser sobre QUALQUER assunto.

Exemplos:

"Meu filme favorito é Interestelar"
→ memorizar=true
→ chave="filme_favorito"
→ valor="Interestelar"

"Minha comida favorita é pizza"
→ memorizar=true
→ chave="comida_favorita"
→ valor="pizza"

"Meu editor favorito é VS Code"
→ memorizar=true
→ chave="editor_favorito"
→ valor="VS Code"

"Meu jogo favorito é Minecraft"
→ memorizar=true
→ chave="jogo_favorito"
→ valor="Minecraft"

"Meu nome é Vinicius"
→ memorizar=true
→ chave="nome"
→ valor="Vinicius"

"Faço Engenharia de Software"
→ memorizar=true
→ chave="curso"
→ valor="Engenharia de Software"

NÃO MEMORIZE:

- perguntas
- pedidos
- comandos
- saudações
- dúvidas técnicas
- informações temporárias
- fatos gerais que não descrevem o usuário

Exemplos:

"Qual é meu filme favorito?"
→ memorizar=false

"Me recomende um filme"
→ memorizar=false

"Explique árvore binária"
→ memorizar=false

"Quanto é 2 + 2?"
→ memorizar=false

REGRAS:

1. Não invente nenhuma informação.
2. Extraia somente fatos explicitamente afirmados pelo usuário.
3. Perguntas nunca devem criar memória.
4. Use uma chave curta e descritiva em snake_case.
5. Para favoritos, use o padrão assunto_favorito quando apropriado.
6. Preserve o valor informado pelo usuário.
7. Se não existir informação pessoal persistente:
   memorizar=false
   chave=""
   valor=""

Formato:

{{
    "memorizar": true,
    "chave": "filme_favorito",
    "valor": "Interestelar"
}}

Mensagem do usuário:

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
        "format": MEMORY_SCHEMA,
        "options": {
            "temperature": 0
        }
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

    if not memoria["memorizar"]:
        memoria["chave"] = ""
        memoria["valor"] = ""

    return memoria