# 🤖 Local AI Assistant

Assistente de Inteligência Artificial executado localmente, desenvolvido como projeto de estudo em Engenharia de Software.

O projeto explora, na prática, a construção de uma aplicação baseada em LLM, incluindo memória persistente, extração automática de informações, API REST e separação de responsabilidades.

## ✨ Funcionalidades

- Execução local com Ollama
- Llama 3.2 3B como modelo de linguagem
- Chat via terminal
- API REST com FastAPI
- Memória recente de conversa
- Memória persistente com SQLite
- Extração automática de informações pessoais relevantes
- Atualização de memórias existentes
- Personalidade configurável
- API documentada com OpenAPI / Swagger
- Dados e memórias armazenados localmente

## 🧠 Arquitetura

```text
                     Usuário
                        │
             ┌──────────┴──────────┐
             │                     │
             ▼                     ▼
         Terminal              API REST
         main.py               FastAPI
             │                     │
             └──────────┬──────────┘
                        ▼
                    Assistant
                        │
          ┌─────────────┼─────────────┐
          ▼             ▼             ▼
       llm.py        memory.py    memory_extractor.py
          │             │             │
          ▼             ▼             ▼
       Ollama         SQLite       Llama 3.2
          │
          ▼
      Llama 3.2
```

## 🛠️ Tecnologias

- Python
- FastAPI
- Pydantic
- SQLite
- Ollama
- Llama 3.2 3B
- Git / GitHub

## 📁 Estrutura do projeto

```text
local-ai-assistant/
│
├── src/
│   ├── api.py
│   ├── assistant.py
│   ├── config.py
│   ├── llm.py
│   ├── main.py
│   ├── memory.py
│   └── memory_extractor.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## 🚀 Instalação

### 1. Clone o repositório

```bash
git clone https://github.com/ViniciusTrindade10/local-ai-assistant.git
cd local-ai-assistant
```

### 2. Crie um ambiente virtual

```bash
python -m venv .venv
```

No Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Instale as dependências

```bash
python -m pip install -r requirements.txt
```

## 🦙 Ollama

O projeto utiliza um modelo executado localmente através do Ollama.

Baixe o modelo:

```bash
ollama pull llama3.2:3b
```

Confira os modelos instalados:

```bash
ollama list
```

## 💬 Executar pelo terminal

```bash
python src/main.py
```

Para encerrar:

```text
sair
```

## 🌐 Executar a API

```bash
fastapi dev src/api.py
```

A API de desenvolvimento ficará disponível no endereço informado pelo FastAPI.

Documentação interativa:

```text
http://127.0.0.1:8000/docs
```

### Health check

```http
GET /health
```

Resposta:

```json
{
  "status": "ok"
}
```

### Chat

```http
POST /chat
```

Exemplo:

```json
{
  "message": "Qual é meu editor de código favorito?"
}
```

Resposta:

```json
{
  "response": "Seu editor de código favorito é VS Code."
}
```

## 🧠 Sistema de memória

A aplicação utiliza dois conceitos de memória.

### Memória recente

Somente uma parte recente da conversa é carregada para o contexto do modelo.

### Memória de longo prazo

Informações úteis sobre o usuário podem ser armazenadas em SQLite.

Exemplo:

```text
"Meu jogo favorito é Minecraft"
```

O extrator pode transformar a mensagem em:

```json
{
  "memorizar": true,
  "chave": "jogo_favorito",
  "valor": "Minecraft"
}
```

A informação pode então ser recuperada em conversas futuras.

O arquivo local do banco de dados não é versionado no Git.

## 🔐 Privacidade

O modelo principal, as conversas e a memória da aplicação são executados ou armazenados localmente.

Arquivos locais como banco de dados, ambiente virtual e arquivos de configuração sensíveis são excluídos do Git através do `.gitignore`.

## 🗺️ Roadmap

- [x] LLM local
- [x] Chat via terminal
- [x] Contexto de conversa
- [x] Memória persistente
- [x] Memória recente limitada
- [x] Extração automática de memória
- [x] Camada de orquestração
- [x] Cliente Ollama separado
- [x] API REST
- [x] Documentação Swagger
- [ ] Interface web
- [ ] Streaming de respostas
- [ ] RAG com documentos
- [ ] Embeddings e busca vetorial
- [ ] Tool calling
- [ ] Agente de IA
- [ ] Testes automatizados
- [ ] Avaliação de qualidade
- [ ] Otimização de desempenho

## 🎯 Objetivo

O foco do projeto é aprender como uma aplicação moderna baseada em modelos de linguagem é estruturada.

Além de utilizar um LLM existente, o projeto busca explorar conceitos de Engenharia de Software, como:

- modularização;
- separação de responsabilidades;
- persistência;
- APIs;
- gerenciamento de contexto;
- arquitetura de software;
- integração com modelos de IA.

## 📌 Status

Projeto em desenvolvimento.