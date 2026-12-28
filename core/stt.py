import io
import speech_recognition as sr

def listen(audio_bytes: bytes) -> str:
    recognizer = sr.Recognizer()
    
    # Wrap raw bytes into an in-memory file so SpeechRecognition can read it
    audio_file = io.BytesIO(audio_bytes)
    
    with sr.AudioFile(audio_file) as source:
        audio_data = recognizer.record(source)
        
    try:
        return recognizer.recognize_google(audio_data)
    except sr.UnknownValueError:
        return ""