from assistant import Assistant


def main():
    ia = Assistant()

    print("IA iniciada!")
    print("Digite 'sair' para encerrar.\n")

    while True:
        mensagem = input("Você: ").strip()

        if mensagem.lower() == "sair":
            print("IA: Até mais!")
            break

        if not mensagem:
            continue

        try:
            print("IA: pensando...")

            resposta = ia.responder(mensagem)

            print(f"\nIA: {resposta}\n")

        except ConnectionError as erro:
            print(f"\nErro: {erro}\n")


if __name__ == "__main__":
    main()