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

def think(command: str) -> str:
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

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=command,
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