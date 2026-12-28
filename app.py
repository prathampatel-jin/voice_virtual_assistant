import streamlit as st
from core.stt import listen
from core.llm import think
from core.tts import speak

st.set_page_config(page_title="Voice Virtual Assistant", page_icon="🎙️", layout="centered")

# Clean, minimal UI styling
st.markdown("""
    <style>
    .block-container { padding-top: 2rem; max-width: 720px; }
    .stChatMessage { border-radius: 12px; padding: 0.75rem 1rem; }
    div[data-testid="stAudioInput"] { margin-top: 0.5rem; }
    </style>
""", unsafe_allow_html=True)

# Cache thinking & voice synthesis so repeated queries respond instantly
@st.cache_data(show_spinner=False)
def cached_think(command: str) -> str:
    return think(command)

@st.cache_data(show_spinner=False)
def cached_speak(text: str, voice: str) -> bytes:
    return speak(text, voice=voice)

# Header
st.title("🎙️ Voice Virtual Assistant")
st.caption("Speak into your microphone or tap a quick command below.")

# Sidebar settings
with st.sidebar:
    st.subheader("Voice Settings")
    voice_choice = st.selectbox(
        "Assistant Voice",
        ["en-IN-NeerjaNeural", "en-IN-PrabhatNeural", "en-US-AriaNeural", "en-US-GuyNeural"],
        index=0,
    )
    voice_enabled = st.toggle("Spoken Audio Reply", value=True)
    if st.button("Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = []

def handle_query(user_text: str):
    # Pass existing history before adding the new message
    prior_history = list(st.session_state.messages)

    st.session_state.messages.append({"role": "user", "content": user_text})
    with st.chat_message("user"):
        st.write(user_text)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            reply_text = think(user_text, history=prior_history)
        st.write(reply_text)

        if voice_enabled:
            audio_bytes = cached_speak(reply_text, voice_choice)
            st.audio(audio_bytes, format="audio/mp3", autoplay=True)

    st.session_state.messages.append({"role": "assistant", "content": reply_text})
    
# Render chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# Quick-action buttons for visitors testing without a mic
st.write("")
cols = st.columns(3)
if cols[0].button("🕒 Current Time", use_container_width=True):
    handle_query("What is the time?")
if cols[1].button("📅 Today's Date", use_container_width=True):
    handle_query("What is today's date?")
if cols[2].button("🐍 About Python", use_container_width=True):
    handle_query("Tell me about Python programming language")

# Voice microphone input
audio_input = st.audio_input("Tap to speak")

if audio_input is not None:
    audio_bytes = audio_input.getvalue()
    if st.session_state.get("last_audio") != audio_bytes:
        st.session_state.last_audio = audio_bytes
        with st.spinner("Transcribing..."):
            user_text = listen(audio_bytes)
        if not user_text:
            st.warning("Couldn't catch that—try speaking a bit closer to the mic.")
        else:
            handle_query(user_text)