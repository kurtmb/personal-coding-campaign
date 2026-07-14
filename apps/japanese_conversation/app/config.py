"""Central configuration loaded from the environment (.env)."""

import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
# The campaign uses one shared .env at the repository root.
REPO_ROOT = BASE_DIR.parent.parent
load_dotenv(REPO_ROOT / ".env")

WEB_DIR = BASE_DIR / "web"
DB_PATH = BASE_DIR / "app_data.sqlite3"

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

# OpenAI model names (everything runs through OpenAI). The repo's shared
# OPENAI_MODEL (from .env) takes precedence for the chat model when set.
CHAT_MODEL = os.getenv("OPENAI_MODEL") or os.getenv("CHAT_MODEL") or "gpt-4o"
TRANSCRIBE_MODEL = os.getenv("TRANSCRIBE_MODEL", "gpt-4o-transcribe")
TTS_MODEL = os.getenv("TTS_MODEL", "gpt-4o-mini-tts")

# Default TTS voice; "nova" is a warm, natural default and is configurable via .env.
TTS_VOICE = os.getenv("TTS_VOICE", "nova")
TTS_INSTRUCTIONS = os.getenv(
    "TTS_INSTRUCTIONS",
    "Speak in natural, friendly Japanese at a relaxed, clear pace suitable for a learner.",
)

# Target learner level for the conversation.
LEVEL_LABEL = "JLPT N4\u2013N3 (upper-beginner to intermediate)"


def require_api_key() -> str:
    if not OPENAI_API_KEY:
        raise RuntimeError(
            "OPENAI_API_KEY is not set. Add it to your .env file in the project root."
        )
    return OPENAI_API_KEY


_client = None


def get_client():
    """Return a lazily-created, shared OpenAI client."""
    global _client
    if _client is None:
        from openai import OpenAI

        _client = OpenAI(api_key=require_api_key())
    return _client
