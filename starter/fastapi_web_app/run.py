"""Run this app locally: `python run.py` (uses the repo's .venv via uvicorn)."""

import uvicorn

if __name__ == "__main__":
    print("\nOpen http://127.0.0.1:8001 in your browser. Ctrl+C to stop.\n")
    uvicorn.run("app.main:app", host="127.0.0.1", port=8001, reload=True)
