import io
import time
import wave
import pygame
import sounddevice as sd
import speech_recognition as sr
from core.llm import think
from core.tts import speak


def listen_local(duration: int = 5, sample_rate: int = 16000) -> str:
    recognizer = sr.Recognizer()
    print("\nListening... Speak now!")

    recording = sd.rec(
        int(duration * sample_rate),
        samplerate=sample_rate,
        channels=1,
        dtype="int16"
    )
    sd.wait()
    print("Processing...")

    wav_buffer = io.BytesIO()
    with wave.open(wav_buffer, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(recording.tobytes())
    wav_buffer.seek(0)

    with sr.AudioFile(wav_buffer) as source:
        audio_data = recognizer.record(source)

    try:
        return recognizer.recognize_google(audio_data)
    except sr.UnknownValueError:
        return ""


def speak_local(text: str):
    audio_file = speak(text)
    pygame.mixer.init()
    pygame.mixer.music.load(audio_file)
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        time.sleep(0.1)
    pygame.mixer.music.unload()


def main():
    print("=== Voice Virtual Assistant Ready ===")
    print("Say 'exit' or 'stop' to quit.\n")
    speak_local("Voice assistant ready. How can I help you?")

    history = []
    while True:
        user_text = listen_local()
        if not user_text:
            continue

        print(f"You: {user_text}")
        if any(word in user_text.lower() for word in ["exit", "quit", "stop", "goodbye"]):
            reply = "Goodbye!"
            print(f"Assistant: {reply}")
            speak_local(reply)
            break

        reply = think(user_text, history=history)
        history.append({"role": "user", "content": user_text})
        history.append({"role": "assistant", "content": reply})

        print(f"Assistant: {reply}")
        speak_local(reply) 

if __name__ == "__main__":
    main()