import streamlit as st
from core.stt import listen
from core.llm import think
from core.tts import speak

st.set_page_config(page_title="Voice Virtual Assistant", layout="centered")
st.title("Voice Virtual Assistant")

# Keep conversation history across Streamlit reruns
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar voice selector
with st.sidebar:
    st.header("Settings")
    voice_choice = st.selectbox(
        "Voice",
        ["en-IN-NeerjaNeural", "en-IN-PrabhatNeural", "en-US-AriaNeural", "en-US-GuyNeural"]
    )
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# Show previous messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# Microphone input
audio_input = st.audio_input("Tap the mic and speak")

if audio_input is not None:
    audio_bytes = audio_input.getvalue()

    # Only process if this is a brand-new recording
    if st.session_state.get("last_audio") != audio_bytes:
        st.session_state.last_audio = audio_bytes

        with st.spinner("Listening..."):
            user_text = listen(audio_bytes)

        if not user_text:
            st.warning("I didn't catch that. Please try speaking again.")
        else:
            st.session_state.messages.append({"role": "user", "content": user_text})
            with st.chat_message("user"):
                st.write(user_text)

            with st.spinner("Thinking..."):
                reply_text = think(user_text)

            st.session_state.messages.append({"role": "assistant", "content": reply_text})
            with st.chat_message("assistant"):
                st.write(reply_text)
                audio_file = speak(reply_text, voice=voice_choice)
                st.audio(audio_file, format="audio/mp3", autoplay=True)