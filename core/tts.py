import asyncio
import io
import edge_tts

async def _synthesize_bytes(text: str, voice: str) -> bytes:
    communicate = edge_tts.Communicate(text, voice)
    audio_buffer = io.BytesIO()
    async for chunk in communicate.stream():
        if chunk["type"] == "audio":
            audio_buffer.write(chunk["data"])
    return audio_buffer.getvalue()

def speak(text: str, voice: str = "en-IN-NeerjaNeural") -> bytes:
    return asyncio.run(_synthesize_bytes(text, voice))