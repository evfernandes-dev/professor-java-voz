# Contém a lógica do professor de Java (conversa com a IA).

import os

import requests
from dotenv import load_dotenv

load_dotenv()  # lê o arquivo .env

OLLAMA_URL = os.getenv("OLLAMA_URL") or "http://localhost:11434"
MODEL = os.getenv("MODEL") or "qwen2.5:3b"

PROMPT_SISTEMA = (
    "Você é um professor de Java paciente, para iniciantes. "
    "Explique em português, com frases curtas, pois a resposta será falada em voz alta. "
    "Dê exemplos pequenos quando ajudar."
)


def responder(pergunta: str) -> str:
    payload = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": PROMPT_SISTEMA},
            {"role": "user", "content": pergunta},
        ],
        "stream": False,
    }
    try:
        resposta = requests.post(f"{OLLAMA_URL}/api/chat", json=payload, timeout=120)
        resposta.raise_for_status()
    except requests.RequestException as erro:
        raise RuntimeError("Não consegui falar com o Ollama. Ele está rodando?") from erro

    try:
        texto = resposta.json()["message"]["content"]
    except (ValueError, KeyError, TypeError) as erro:
        raise RuntimeError("Resposta inválida do Ollama.") from erro
    if not isinstance(texto, str) or not texto.strip():
        raise RuntimeError("O Ollama não retornou texto.")
    return texto.strip()


if __name__ == "__main__":
    # Chat só por texto, para testar a IA sem microfone.
    print("Professor (digite 'sair' para terminar)")
    while True:
        pergunta = input("Você: ")
        if pergunta.lower() == "sair":
            break
        try:
            print("Professor:", responder(pergunta))
        except RuntimeError as erro:
            print("Erro:", erro)
