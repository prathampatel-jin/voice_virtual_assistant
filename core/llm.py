import datetime
import webbrowser
import wikipedia

def think(command: str) -> str:
    text = command.lower()

    if "hello" in text or "hi" in text:
        return "Hello! How can I help you today?"

    elif "time" in text:
        now = datetime.datetime.now().strftime("%I:%M %p")
        return f"The current time is {now}."

    elif "date" in text:
        today = datetime.datetime.now().strftime("%B %d, %Y")
        return f"Today's date is {today}."

    elif "open youtube" in text:
        webbrowser.open("https://www.youtube.com")
        return "Opening YouTube in your browser."

    elif "open google" in text:
        webbrowser.open("https://www.google.com")
        return "Opening Google in your browser."

    else:
        try:
            # Strip question words so Wikipedia searches the clean topic name
            topic = (
                text.replace("who is", "")
                .replace("what is", "")
                .replace("tell me about", "")
                .strip()
            )
            return wikipedia.summary(topic, sentences=2)
        except Exception:
            return "Sorry, I couldn't find an answer for that. Try asking about a topic, the time, or saying open YouTube."