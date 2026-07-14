"""App identity + configuration.

`create_app.py` rewrites the IDENTITY constants below when it generates a new app,
so keep them simple and on their own lines.
"""

import os
from pathlib import Path

from dotenv import load_dotenv

# Load the repo-root .env if present (one shared env for the whole campaign).
load_dotenv(Path(__file__).resolve().parents[3] / ".env")

# --- IDENTITY (create_app.py rewrites these) ---
APP_NAME = "starter_web_app"
DISPLAY_NAME = "Starter Web App"
DESCRIPTION = "A minimal FastAPI starter you can turn into anything."
INTERFACE_LANGUAGE = "en"
REQUIRES_OPENAI = False
# --- END IDENTITY ---

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "") or "gpt-4o"
