# Lesson 2 — Speak Across Empires

**Goal:** Run the Japanese conversation app and have one real exchange.

## What happens
You add your **own** OpenAI API key (privately), start the local server, open the
app in Chrome, and speak Japanese with the tutor.

## Steps
1. Create your key at https://platform.openai.com/api-keys
2. Copy the example env file and paste your key into it (your guide will help; it
   will never display your key):
   ```bash
   cp .env.example .env
   # edit .env → set OPENAI_API_KEY=sk-...
   ```
3. Confirm the key file is private:
   ```bash
   git status        # .env should NOT appear
   ```
4. Start the app:
   ```bash
   python3 scripts/run_japanese_app.py
   ```
5. Open http://127.0.0.1:8000 in **Chrome**, allow the microphone, pick
   *Ordering at a Restaurant*, and reply out loud. Tap **Send**.

## Victory
You complete **one successful Japanese conversational exchange** in the browser.

## Concepts (optional)
- `concepts/what_is_an_api.md`
- `concepts/how_language_models_work.md`

## Next
Lesson 3 — Make Your Mark.
