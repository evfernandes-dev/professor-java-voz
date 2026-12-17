# Java Voice Tutor

Ask a Java question in Portuguese and hear the answer. The app transcribes
speech locally with faster-whisper, asks Ollama and reads the reply aloud
with pyttsx3. It removes the temporary recording after transcription.

## Run

Use Python 3.10+, a running Ollama server, a microphone and a system voice.
On Linux, install PortAudio and eSpeak NG for audio input and speech.

```sh
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
ollama pull qwen2.5:3b
python main.py
```

The first run downloads the Whisper model. Press Enter, wait for the prompt,
speak and pause for a second. Press Ctrl+C to quit.

For text chat, run `python professor.py`. To change the models or server,
copy [.env.example](.env.example) to `.env` and edit the values.

Run `python -m unittest` for offline tests with simulated audio and Ollama.
