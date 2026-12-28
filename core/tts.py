import asyncio
import edge_tts

async def _create_mp3(text: str, voice: str, filename: str):
    communicate = edge_tts.Communicate(text, voice)
    await communicate.save(filename)

def speak(text: str, voice: str = "en-IN-NeerjaNeural", filename: str = "reply.mp3") -> str:
    asyncio.run(_create_mp3(text, voice, filename))
    return filename