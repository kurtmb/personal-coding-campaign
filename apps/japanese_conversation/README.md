# Japanese Conversation App

Practice speaking Japanese with an AI tutor. The app speaks a line of Japanese
(voice-first; tap to reveal kanji + hiragana + English), you reply out loud
(walkie-talkie mic → OpenAI transcription), and an in-character tutor drives a
goal-based scenario (start with *Ordering at a Restaurant*). At the end you can
get a feedback summary.

Everything runs through **OpenAI**:
- Conversation — `gpt-4o` (structured kanji / hiragana / English + goal tracking)
- Speech-to-text — `gpt-4o-transcribe` (Japanese only)
- Text-to-speech — `gpt-4o-mini-tts`

## Run it (from the repo root)
```bash
python3 scripts/run_japanese_app.py
```
Then open http://127.0.0.1:8000 in Chrome and allow microphone access.

## Test it (no API key needed)
```bash
cd apps/japanese_conversation
../../.venv/bin/python -m pytest
```

## How it fits together
1. The browser shows the interface and captures your voice.
2. The local Python server receives the audio and reads your API key from `.env`.
3. The server sends requests to OpenAI and returns the tutor's reply + audio.
4. Conversations are stored locally in `app_data.sqlite3` (git-ignored).

## Make it yours (ideas)
- Change the tutor's greeting or personality.
- Add a new scenario in `app/scenarios.py`.
- Change the target proficiency level in `app/config.py` (`LEVEL_LABEL`).
- Add another interface language.
