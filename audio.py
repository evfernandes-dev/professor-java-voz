# Responsável por gravar a voz e reproduzir o áudio das respostas.

import collections
import os
import tempfile
import wave

import numpy as np
import pyttsx3
import sounddevice as sd
from dotenv import load_dotenv
from faster_whisper import WhisperModel

load_dotenv()

WHISPER_MODEL = os.getenv("WHISPER_MODEL") or "small"
model = WhisperModel(WHISPER_MODEL, device="cpu", compute_type="int8")

TAXA = 16000
BLOCO = 480                  # 30 ms por pedaço de áudio
SILENCIO_PARA_PARAR = 1.2    # segundos de silêncio que encerram a gravação
TEMPO_MAXIMO = 15            # limite para não gravar para sempre
ESPERA_MAXIMA = 8            # tempo esperando a pessoa começar a falar

PROMPT_JAVA = (
    "Termos de Java: ArrayList, HashMap, HashSet, LinkedList, String, "
    "StringBuilder, Spring Boot, JPA, Maven, JUnit, interface, classe abstrata, "
    "herança, polimorfismo, encapsulamento, construtor, método estático, "
    "Optional, Stream, lambda, exceção, try-catch."
)

# motor de voz do sistema (no Windows usa o SAPI)
motor = pyttsx3.init()
motor.setProperty("rate", 170)  # velocidade da fala


def _volume(bloco) -> float:
    """Calcula o volume (RMS) de um pedaço de áudio."""
    return float(np.sqrt(np.mean(bloco.astype(np.float32) ** 2)))


def _limite_de_fala(stream) -> float:
    """Escuta o ambiente por meio segundo e define o volume mínimo de fala."""
    volumes = []
    for _ in range(15):
        bloco, _ = stream.read(BLOCO)
        volumes.append(_volume(bloco))

    ruido = sum(volumes) / len(volumes)
    return max(300.0, ruido * 3)


def gravar(pasta: str | None = None) -> str:
    """Grava até a pessoa parar de falar e devolve o caminho do WAV."""
    with sd.InputStream(samplerate=TAXA, channels=1, dtype="int16", blocksize=BLOCO) as stream:
        limite = _limite_de_fala(stream)
        print("Pode falar...")

        blocos = []
        inicio = collections.deque(maxlen=10)  # guarda 0,3 s antes da fala
        falando = False
        silencio = 0.0
        duracao = 0.0
        esperando = 0.0

        while True:
            bloco, _ = stream.read(BLOCO)
            volume = _volume(bloco)

            if not falando:
                inicio.append(bloco.copy())
                esperando += BLOCO / TAXA

                if volume > limite:
                    falando = True
                    blocos.extend(inicio)
                    inicio.clear()
                elif esperando >= ESPERA_MAXIMA:
                    raise RuntimeError("Nenhuma fala detectada. Tente de novo.")
            else:
                blocos.append(bloco.copy())
                duracao += BLOCO / TAXA

                if volume > limite:
                    silencio = 0.0
                else:
                    silencio += BLOCO / TAXA
                    if silencio >= SILENCIO_PARA_PARAR:
                        break

                if duracao >= TEMPO_MAXIMO:
                    break

    audio = np.concatenate(blocos)

    with tempfile.NamedTemporaryFile(dir=pasta, suffix=".wav", delete=False) as wav:
        with wave.open(wav, "wb") as arquivo:
            arquivo.setnchannels(1)
            arquivo.setsampwidth(2)  # 16 bits
            arquivo.setframerate(TAXA)
            arquivo.writeframes(audio.tobytes())
        return wav.name


def transcrever(caminho: str) -> str:
    """Transforma o áudio gravado em texto com o Whisper local."""
    segmentos, _ = model.transcribe(
        caminho,
        language="pt",
        beam_size=5,
        vad_filter=True,
        initial_prompt=PROMPT_JAVA,
    )

    texto = " ".join(segmento.text for segmento in segmentos)
    return texto.strip()


def falar(texto: str):
    """Lê o texto em voz alta."""
    motor.say(texto)
    motor.runAndWait()
