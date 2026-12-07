const form = document.getElementById("chat-form");
const input = document.getElementById("message-input");
const chat = document.getElementById("chat");

const sendButton =
    form.querySelector("button");

const newConversationButton =
    document.getElementById(
        "new-conversation"
    );


function adicionarMensagem(texto, tipo) {
    const mensagem =
        document.createElement("div");

    mensagem.classList.add(
        "message",
        tipo
    );

    const avatar =
        document.createElement("div");

    avatar.classList.add("avatar");

    avatar.textContent =
        tipo === "user"
            ? "EU"
            : "AI";


    const bubble =
        document.createElement("div");

    bubble.classList.add("bubble");

    bubble.textContent = texto;


    mensagem.appendChild(avatar);
    mensagem.appendChild(bubble);

    chat.appendChild(mensagem);

    chat.scrollTop =
        chat.scrollHeight;

    return mensagem;
}


function adicionarIndicadorDigitando() {
    const mensagem =
        document.createElement("div");

    mensagem.classList.add(
        "message",
        "assistant"
    );


    const avatar =
        document.createElement("div");

    avatar.classList.add("avatar");
    avatar.textContent = "AI";


    const bubble =
        document.createElement("div");

    bubble.classList.add(
        "bubble",
        "typing"
    );

    bubble.textContent = "● ● ●";


    mensagem.appendChild(avatar);
    mensagem.appendChild(bubble);

    chat.appendChild(mensagem);

    chat.scrollTop =
        chat.scrollHeight;

    return mensagem;
}


function definirCarregando(carregando) {
    input.disabled = carregando;

    sendButton.disabled =
        carregando;

    newConversationButton.disabled =
        carregando;

    sendButton.textContent =
        carregando
            ? "Pensando..."
            : "Enviar";
}


async function enviarMensagem(mensagem) {
    const resposta = await fetch(
        "/chat",
        {
            method: "POST",

            headers: {
                "Content-Type":
                    "application/json"
            },

            body: JSON.stringify({
                message: mensagem
            })
        }
    );

    if (!resposta.ok) {
        let detalhe =
            "Erro ao conversar com a IA.";

        try {
            const erro =
                await resposta.json();

            if (erro.detail) {
                detalhe = erro.detail;
            }

        } catch {
            // Mantém o erro padrão.
        }

        throw new Error(detalhe);
    }

    return resposta.json();
}


async function iniciarNovaConversa() {
    const resposta = await fetch(
        "/conversation/new",
        {
            method: "POST"
        }
    );

    if (!resposta.ok) {
        throw new Error(
            "Não foi possível iniciar uma nova conversa."
        );
    }

    return resposta.json();
}


function limparChatVisual() {
    chat.innerHTML = "";

    adicionarMensagem(
        "Nova conversa iniciada. Suas memórias permanentes foram mantidas.",
        "assistant"
    );
}


form.addEventListener(
    "submit",
    async (event) => {
        event.preventDefault();

        const mensagem =
            input.value.trim();

        if (!mensagem) {
            return;
        }

        adicionarMensagem(
            mensagem,
            "user"
        );

        input.value = "";

        definirCarregando(true);

        const indicador =
            adicionarIndicadorDigitando();

        try {
            const resultado =
                await enviarMensagem(
                    mensagem
                );

            indicador.remove();

            adicionarMensagem(
                resultado.response,
                "assistant"
            );

        } catch (erro) {
            indicador.remove();

            adicionarMensagem(
                `Erro: ${erro.message}`,
                "assistant"
            );

        } finally {
            definirCarregando(false);

            input.focus();
        }
    }
);


newConversationButton.addEventListener(
    "click",
    async () => {
        definirCarregando(true);

        try {
            await iniciarNovaConversa();

            limparChatVisual();

        } catch (erro) {
            adicionarMensagem(
                `Erro: ${erro.message}`,
                "assistant"
            );

        } finally {
            definirCarregando(false);

            input.focus();
        }
    }
);