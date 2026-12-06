# Professor Java (Voice)

A simple voice assistant to study Java. You ask with your voice and it answers out loud.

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
