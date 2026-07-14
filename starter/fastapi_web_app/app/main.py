"""A minimal, fully-working FastAPI web app.

It serves one page and a /health endpoint. Generated apps start from this and add
their own features. Run it with `python run.py` from the app folder.
"""

from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from . import config

BASE_DIR = Path(__file__).resolve().parent.parent
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

app = FastAPI(title=config.DISPLAY_NAME)
app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "app": config.APP_NAME}


@app.get("/", response_class=HTMLResponse)
def index(request: Request) -> HTMLResponse:
    # Starlette's current API is TemplateResponse(request, name, context).
    return templates.TemplateResponse(
        request,
        "index.html",
        {
            "display_name": config.DISPLAY_NAME,
            "description": config.DESCRIPTION,
        },
    )
