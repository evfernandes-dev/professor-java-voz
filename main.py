# Ponto de entrada: inicia o assistente de voz para estudar Java.


def main():
    print("Professor Java por voz")
    print("Enter = fazer uma pergunta | Ctrl+C = sair")
    print("Carregando modelo de voz...")

    try:
        # importa aqui para o aviso aparecer antes de carregar o modelo
        import audio
        import professor

        while True:
            input("Pressione Enter para falar...")
            try:
                caminho = audio.gravar()
                pergunta = audio.transcrever(caminho)

                if not pergunta.strip():
                    print("Não entendi, tente novamente")
                    continue

                print("Você:", pergunta)
                resposta = professor.responder(pergunta)
                print("Professor:", resposta)
                audio.falar(resposta)
            except Exception as erro:
                print("Erro:", erro)
    except (KeyboardInterrupt, EOFError):
        print()

    print("Até mais!")


if __name__ == "__main__":
    main()
