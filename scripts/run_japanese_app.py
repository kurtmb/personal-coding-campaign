"""run_japanese_app.py — launch the Japanese conversation app locally.

Starts the FastAPI server from apps/japanese_conversation using the repo's .venv,
then you open the printed URL in Chrome.

    python3 scripts/run_japanese_app.py
"""

from __future__ import annotations

import platform
import subprocess
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
APP_DIR = REPO_ROOT / "apps" / "japanese_conversation"
HOST, PORT = "127.0.0.1", "8000"


def venv_python() -> Path:
    if platform.system() == "Windows":
        return REPO_ROOT / ".venv" / "Scripts" / "python.exe"
    return REPO_ROOT / ".venv" / "bin" / "python"


def main() -> int:
    py = venv_python()
    if not py.exists():
        print("No .venv found. Run: python3 scripts/bootstrap.py")
        return 1
    if not (APP_DIR / "app" / "main.py").exists():
        print(f"App not found at {APP_DIR}. Is the repository complete?")
        return 1
    if not (REPO_ROOT / ".env").exists():
        print("No .env found. Copy .env.example to .env and add your OpenAI key first.")
        return 1

    print("\nThe server lives. Open this in Chrome:\n")
    print(f"    http://{HOST}:{PORT}\n")
    print("Press Ctrl+C to stop.\n")
    # Run uvicorn from the app directory so `app.main:app` resolves.
    return subprocess.run(
        [str(py), "-m", "uvicorn", "app.main:app", "--host", HOST, "--port", PORT],
        cwd=APP_DIR,
    ).returncode


if __name__ == "__main__":
    raise SystemExit(main())
