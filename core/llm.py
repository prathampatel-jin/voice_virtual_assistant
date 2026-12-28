import datetime
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

def _get_client():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        try:
            import streamlit as st
            api_key = st.secrets.get("GEMINI_API_KEY")
        except Exception:
            pass
    return genai.Client(api_key=api_key) if api_key else None

def think(command: str, history: list[dict] | None = None) -> str:
    text = command.lower().strip()

    if "time" in text:
        now = datetime.datetime.now().strftime("%I:%M %p")
        return f"The current time is {now}."

    if "date" in text:
        today = datetime.datetime.now().strftime("%B %d, %Y")
        return f"Today's date is {today}."

    client = _get_client()
    if client is None:
        return "Gemini API key is missing. Add GEMINI_API_KEY to your .env file or Streamlit Secrets."

    # Build multi-turn conversation history (keep last 10 messages to stay fast and within limits)
    contents = []
    if history:
        for msg in history[-10:]:
            role = "model" if msg["role"] == "assistant" else "user"
            contents.append(
                types.Content(
                    role=role,
                    parts=[types.Part.from_text(text=msg["content"])],
                )
            )

    contents.append(
        types.Content(
            role="user",
            parts=[types.Part.from_text(text=command)],
        )
    )

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=contents,
            config=types.GenerateContentConfig(
                system_instruction=(
                    "You are a concise, helpful voice assistant. "
                    "Reply in 2 to 3 short spoken sentences without markdown formatting or bullet points."
                ),
                max_output_tokens=200,
            ),
        )
        return response.text.strip()
    except Exception as e:
        return f"Sorry, I hit an API error: {e}"