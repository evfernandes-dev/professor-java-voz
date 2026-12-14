# Ponto de entrada: inicia o assistente de voz para estudar Java.

import tempfile


def main():
    print("Professor Java por voz")
    print("Enter = fazer uma pergunta | Ctrl+C = sair")
    print("Carregando modelo de voz...")

    # importa aqui para o aviso aparecer antes de carregar o modelo
    import audio
    import professor

    while True:
        try:
            input("Pressione Enter para falar...")
            with tempfile.TemporaryDirectory() as pasta:
                caminho = audio.gravar(pasta)
                pergunta = audio.transcrever(caminho)

            if not pergunta.strip():
                print("Não entendi, tente novamente")
                continue

            print("Você:", pergunta)
            resposta = professor.responder(pergunta)  # a IA responde
            print("Professor:", resposta)
            audio.falar(resposta)
        except (EOFError, KeyboardInterrupt):
            break
        except (OSError, RuntimeError, ValueError, audio.sd.PortAudioError) as erro:
            print("Erro:", erro)

    print("Até mais!")


if __name__ == "__main__":
    main()
