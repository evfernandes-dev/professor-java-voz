# Professor Java (Voice)

A simple voice assistant to study Java. You ask with your voice and it answers out loud.

## How it works

1. You speak, and the recording stops when you pause.
2. The audio is transcribed to text.
3. Ollama answers as a patient Java teacher.
4. The computer speaks the answer.

## Setup

1. Install [Ollama](https://ollama.com) and pull a model:
   ```
   ollama pull qwen2.5:3b
   ```
2. Install the Python packages:
   ```
   pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` and edit it if needed.
4. Run:
   ```
   python main.py
   ```

Press Enter, speak, pause for about a second, and wait for the answer.

## Notes

- A microphone is required.
- Speech transcription uses faster-whisper locally (the model is downloaded on the first run and works offline after that).
- The answers are generated locally by Ollama.
