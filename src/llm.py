import json
import urllib.error
import urllib.request

try:
    from .config import MODEL, URL
except ImportError:
    from config import MODEL, URL


def conversar(messages, timeout=180):
    dados = {
        "model": MODEL,
        "messages": messages,
        "stream": False
    }

    requisicao = urllib.request.Request(
        URL,
        data=json.dumps(dados).encode("utf-8"),
        headers={
            "Content-Type": "application/json"
        },
        method="POST"
    )

    try:
        with urllib.request.urlopen(
            requisicao,
            timeout=timeout
        ) as resposta:
            resultado = json.loads(
                resposta.read().decode("utf-8")
            )

        return resultado["message"]["content"]

    except urllib.error.URLError as erro:
        raise ConnectionError(
            f"Não foi possível conectar ao Ollama: {erro}"
        ) from erro