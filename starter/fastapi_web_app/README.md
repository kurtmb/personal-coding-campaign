# Starter Web App

A minimal, working FastAPI web app: one homepage, one `/health` endpoint, static
CSS, and a little JavaScript. It runs as-is, and it's the template the campaign
copies when you generate your own app.

## Run it
```bash
# from the repo root, with the environment set up:
cd starter/fastapi_web_app
../../.venv/bin/python run.py
```
Then open http://127.0.0.1:8001

## Test it
```bash
../../.venv/bin/python -m pytest
```

## Make it yours
Your app's identity lives in `app/config.py` (name, display name, description,
language, whether it needs OpenAI). The campaign's `scripts/create_app.py` fills
these in for you when it generates a new app.
