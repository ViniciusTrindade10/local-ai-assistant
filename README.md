# 🤖 Local AI Assistant

Assistente de IA executado localmente, desenvolvido como projeto de estudo em Engenharia de Software.

O objetivo é explorar na prática conceitos de **LLMs, memória persistente, RAG, agentes de IA, APIs e arquitetura de software**, construindo gradualmente um assistente inteligente que funciona no próprio computador.

## 🚀 Funcionalidades atuais

- Chat com modelo de linguagem local
- Execução local utilizando Ollama
- Llama 3.2 3B como modelo inicial
- Conversas com contexto
- Memória persistente usando SQLite
- Dados pessoais armazenados apenas localmente
- Projeto versionado com Git

## 🧠 Arquitetura atual

```text
          Usuário
             │
             ▼
          main.py
          /     \
         ▼       ▼
   memory.py    Ollama
       │           │
       ▼           ▼
    SQLite    Llama 3.2 3B
```

## 🛠️ Tecnologias

- Python
- Ollama
- Llama 3.2
- SQLite
- Git

## 📦 Estrutura

```text
local-ai-assistant/
├── src/
│   ├── main.py
│   └── memory.py
├── .gitignore
└── README.md
```

O banco de dados local e o ambiente virtual não são versionados.

## 🎯 Roadmap

- [x] Executar um LLM localmente
- [x] Integrar Python com o modelo
- [x] Criar chat contínuo
- [x] Implementar contexto de conversa
- [x] Implementar memória persistente
- [ ] Melhorar o gerenciamento de memória
- [ ] Criar personalidade própria para o assistente
- [ ] Criar API REST com FastAPI
- [ ] Desenvolver interface web
- [ ] Implementar RAG
- [ ] Implementar ferramentas
- [ ] Evoluir para um agente de IA
- [ ] Criar testes e avaliações
- [ ] Otimizar desempenho

## 📚 Objetivo acadêmico

Este projeto está sendo desenvolvido com foco no aprendizado prático de Engenharia de Software e Inteligência Artificial.

A proposta não é apenas consumir um modelo pronto, mas entender e implementar as diferentes camadas que formam uma aplicação moderna baseada em LLMs.

## ⚠️ Status

Projeto em desenvolvimento.