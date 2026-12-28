# Voice Virtual Assistant

A modular Python AI Voice Assistant with two ways to run: an interactive Streamlit web interface (`app.py`) and a hands-free desktop terminal mode (`main.py`). It captures microphone input, transcribes speech to text, processes commands and Wikipedia queries, and responds aloud with neural text-to-speech.

> **Live Demo:** *(Paste your `.streamlit.app` link here after deploying on Streamlit Community Cloud)*

## Features
- **Dual Modes:** Run in your browser with Streamlit (`app.py`) or directly on your computer via the terminal (`main.py`).
- **Speech-to-Text (`core/stt.py` & `main.py`):** Captures browser audio or live desktop microphone input (`sounddevice`) and transcribes speech via `SpeechRecognition`.
- **Command & Knowledge Engine (`core/llm.py`):** Handles time/date queries, quick web links, and general knowledge lookups via `wikipedia`.
- **Neural Text-to-Speech (`core/tts.py`):** Generates natural-sounding audio responses using `edge-tts` and plays them in-browser or locally through `pygame`.

## Project Structure
voice-virtual-assistant/
├── app.py              # Streamlit web interface
├── main.py             # Local desktop terminal mode
├── core/
│   ├── stt.py          # Browser speech-to-text module
│   ├── llm.py          # Query processing and Wikipedia lookup
│   └── tts.py          # Text-to-speech synthesis
├── requirements.txt    # Python dependencies
├── .gitignore          # Ignored files and virtual environment
└── README.md           # Project documentation