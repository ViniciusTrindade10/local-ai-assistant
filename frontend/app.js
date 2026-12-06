const form = document.getElementById("chat-form");
const input = document.getElementById("message-input");
const chat = document.getElementById("chat");
const button = form.querySelector("button");


function adicionarMensagem(texto, tipo) {
    const mensagem = document.createElement("div");

    mensagem.classList.add(
        "message",
        tipo
    );

    const avatar = document.createElement("div");
    avatar.classList.add("avatar");

    avatar.textContent =
        tipo === "user"
            ? "EU"
            : "AI";

    const bubble = document.createElement("div");
    bubble.classList.add("bubble");

    // Usamos textContent para inserir texto,
    // não HTML vindo da resposta.
    bubble.textContent = texto;

    mensagem.appendChild(avatar);
    mensagem.appendChild(bubble);

    chat.appendChild(mensagem);

    chat.scrollTop = chat.scrollHeight;

    return mensagem;
}


function definirCarregando(carregando) {
    input.disabled = carregando;
    button.disabled = carregando;

    button.textContent =
        carregando
            ? "Pensando..."
            : "Enviar";
}


async function enviarMensagem(mensagem) {
    const resposta = await fetch("/chat", {
        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            message: mensagem
        })
    });

    if (!resposta.ok) {
        let detalhe = "Erro ao conversar com a IA.";

        try {
            const erro = await resposta.json();

            if (erro.detail) {
                detalhe = erro.detail;
            }
        } catch {
            // Mantém a mensagem padrão.
        }

        throw new Error(detalhe);
    }

    return resposta.json();
}


form.addEventListener(
    "submit",
    async (event) => {
        event.preventDefault();

        const mensagem = input.value.trim();

        if (!mensagem) {
            return;
        }

        adicionarMensagem(
            mensagem,
            "user"
        );

        input.value = "";

        definirCarregando(true);

        try {
            const resultado =
                await enviarMensagem(mensagem);

            adicionarMensagem(
                resultado.response,
                "assistant"
            );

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