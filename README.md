# Java Voice Tutor

Voice assistant that helps you study Java: you speak, it answers out loud.

## Stack

`Python` · `faster-whisper` · `Ollama` · `pyttsx3`

## How it works

speech → local transcription (faster-whisper) → Ollama answers as a patient Java teacher → text-to-speech.

## Run

```bash
ollama pull qwen2.5:3b
pip install -r requirements.txt
cp .env.example .env
python main.py
```

Press Enter, speak and pause for about a second. A microphone is required.

To try only the teacher, by text and without a microphone, run `python professor.py`.

## Tests

```bash
python -m unittest
```

They replace the microphone, Whisper and Ollama with fakes.
