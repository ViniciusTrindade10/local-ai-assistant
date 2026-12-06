from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

try:
    from .assistant import Assistant
except ImportError:
    from assistant import Assistant


app = FastAPI(
    title="Local AI Assistant API",
    version="0.2.0"
)


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    response: str


ia = Assistant()


@app.get("/health")
def health():
    return {
        "status": "ok"
    }


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    mensagem = request.message.strip()

    if not mensagem:
        raise HTTPException(
            status_code=400,
            detail="A mensagem não pode estar vazia."
        )

    try:
        resposta = ia.responder(mensagem)

        return ChatResponse(
            response=resposta
        )

    except ConnectionError as erro:
        raise HTTPException(
            status_code=503,
            detail=str(erro)
        ) from erro 