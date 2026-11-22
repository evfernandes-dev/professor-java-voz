# Responsável por gravar a voz e reproduzir o áudio das respostas.

import os
import tempfile
import wave

import pyttsx3
import sounddevice as sd
import speech_recognition as sr

TAXA = 16000  # qualidade da gravação
DURACAO = 5   # segundos que o programa grava

# motor de voz do sistema (no Windows usa o SAPI)
motor = pyttsx3.init()
motor.setProperty("rate", 170)  # velocidade da fala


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


def transcrever(caminho: str) -> str:
    """Transforma o áudio gravado em texto."""
    reconhecedor = sr.Recognizer()

    with sr.AudioFile(caminho) as fonte:
        audio = reconhecedor.record(fonte)

    try:
        # reconhecimento gratuito do Google (precisa de internet)
        return reconhecedor.recognize_google(audio, language="pt-BR")
    except sr.UnknownValueError:
        return ""  # não deu para entender a fala
    except sr.RequestError as erro:
        raise RuntimeError("Falha no reconhecimento de voz. A internet está ok?") from erro


def falar(texto: str):
    """Lê o texto em voz alta."""
    motor.say(texto)
    motor.runAndWait()
