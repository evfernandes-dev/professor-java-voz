# Responsável por gravar a voz e reproduzir o áudio das respostas.

import os
import tempfile
import wave

import sounddevice as sd

TAXA = 16000  # qualidade da gravação
DURACAO = 5   # segundos que o programa grava


def gravar() -> str:
    """Grava 5 segundos de áudio e devolve o caminho do arquivo WAV."""
    print(f"Gravando por {DURACAO} segundos... pode falar.")
    audio = sd.rec(int(DURACAO * TAXA), samplerate=TAXA, channels=1, dtype="int16")
    sd.wait()  # espera a gravação terminar

    caminho = os.path.join(tempfile.gettempdir(), "pergunta.wav")
    with wave.open(caminho, "wb") as arquivo:
        arquivo.setnchannels(1)
        arquivo.setsampwidth(2)  # 16 bits
        arquivo.setframerate(TAXA)
        arquivo.writeframes(audio.tobytes())

    return caminho
