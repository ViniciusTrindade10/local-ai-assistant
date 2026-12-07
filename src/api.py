from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

try:
    from .assistant import Assistant
except ImportError:
    from assistant import Assistant


BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"


app = FastAPI(
    title="Local AI Assistant API",
    version="0.4.0"
)


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    response: str


ia = Assistant()


app.mount(
    "/static",
    StaticFiles(
        directory=FRONTEND_DIR
    ),
    name="static"
)


@app.get("/")
def frontend():
    return FileResponse(
        FRONTEND_DIR / "index.html"
    )


@app.get("/health")
def health():
    return {
        "status": "ok"
    }


@app.post(
    "/chat",
    response_model=ChatResponse
)
def chat(request: ChatRequest):
    mensagem = request.message.strip()

    if not mensagem:
        raise HTTPException(
            status_code=400,
            detail=(
                "A mensagem não pode "
                "estar vazia."
            )
        )

    try:
        resposta = ia.responder(
            mensagem
        )

        return ChatResponse(
            response=resposta
        )

    except ConnectionError as erro:
        raise HTTPException(
            status_code=503,
            detail=str(erro)
        ) from erro


@app.post("/conversation/new")
def nova_conversa():
    ia.nova_conversa()

    return {
        "status": "ok"
    }