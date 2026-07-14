"""Speech helpers: OpenAI text-to-speech and speech-to-text (+ quick translation).

All audio work goes through OpenAI to keep everything on one platform:
- TTS  : gpt-4o-mini-tts
- STT  : gpt-4o-transcribe
"""

from . import config


def synthesize(text: str, voice: str | None = None) -> bytes:
    """Return spoken Japanese audio (mp3 bytes) for the given text."""
    client = config.get_client()
    with client.audio.speech.with_streaming_response.create(
        model=config.TTS_MODEL,
        voice=voice or config.TTS_VOICE,
        input=text,
        instructions=config.TTS_INSTRUCTIONS,
        response_format="mp3",
    ) as response:
        return response.read()


def transcribe(audio_bytes: bytes, filename: str = "audio.webm") -> str:
    """Transcribe user speech as Japanese only.

    We force `language="ja"` and bias the model with a Japanese prompt so it never
    tries to map the audio onto English or romaji — output stays in Japanese script.
    """
    client = config.get_client()
    result = client.audio.transcriptions.create(
        model=config.TRANSCRIBE_MODEL,
        file=(filename, audio_bytes),
        language="ja",
        prompt="日本語の会話です。日本語（漢字・ひらがな・カタカナ）で書き起こしてください。",
    )
    return (result.text or "").strip()


def translate_to_english(japanese_text: str) -> str:
    """Quick, literal-ish English translation of a Japanese line."""
    if not japanese_text:
        return ""
    client = config.get_client()
    resp = client.chat.completions.create(
        model=config.CHAT_MODEL,
        messages=[
            {
                "role": "system",
                "content": "Translate the user's Japanese into natural English. Reply with only the translation, no quotes or notes.",
            },
            {"role": "user", "content": japanese_text},
        ],
        temperature=0.2,
    )
    return (resp.choices[0].message.content or "").strip()
