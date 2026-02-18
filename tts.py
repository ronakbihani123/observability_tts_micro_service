import asyncio

async def generate_tts(text: str):
    await asyncio.sleep(1)  # simulate latency
    return f"audio_for_{text}"
