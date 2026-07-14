"""FastAPI application entrypoint for the Japanese conversation practice app."""

from contextlib import asynccontextmanager

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.responses import FileResponse, Response
from fastapi.staticfiles import StaticFiles

from . import config, conversation, db, scenarios, speech
from . import summary as summary_mod
from .schemas import StartSessionRequest, TTSRequest, TurnRequest


@asynccontextmanager
async def lifespan(app: FastAPI):
    db.init_db()
    yield


app = FastAPI(title="Japanese Conversation Practice", lifespan=lifespan)


def _session_or_404(session_id: int) -> dict:
    session = db.get_session(session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    return session


def _history_for(session_id: int) -> list[dict]:
    """Build the model-facing history (role + japanese text) from stored messages."""
    history = []
    for m in db.get_messages(session_id):
        text = m["kanji"] if m["role"] == "assistant" else (m["kanji"] or m["english"])
        history.append({"role": m["role"], "content": text})
    return history


@app.get("/api/health")
def health() -> dict:
    return {
        "status": "ok",
        "chat_model": config.CHAT_MODEL,
        "tts_model": config.TTS_MODEL,
        "transcribe_model": config.TRANSCRIBE_MODEL,
        "api_key_present": bool(config.OPENAI_API_KEY),
    }


@app.get("/api/scenarios")
def get_scenarios() -> dict:
    return {"scenarios": scenarios.list_scenarios()}


@app.post("/api/tts")
def tts(req: TTSRequest) -> Response:
    audio = speech.synthesize(req.text, req.voice)
    return Response(content=audio, media_type="audio/mpeg")


@app.post("/api/stt")
async def stt(file: UploadFile = File(...)) -> dict:
    audio = await file.read()
    japanese = speech.transcribe(audio, file.filename or "audio.webm")
    english = speech.translate_to_english(japanese)
    return {"japanese": japanese, "english": english}


@app.post("/api/sessions")
def start_session(req: StartSessionRequest) -> dict:
    scenario = scenarios.get_scenario(req.scenario_id)
    if not scenario:
        raise HTTPException(status_code=404, detail="Unknown scenario")
    session_id = db.create_session(scenario.id, scenario.title_en)
    # The opening line is scripted so the scene always starts consistently.
    db.add_message(
        session_id,
        role="assistant",
        kanji=scenario.opening_line_ja,
        hiragana=scenario.opening_line_hiragana,
        english=scenario.opening_line_english,
        goal_note=f"Goal: {scenario.goal}",
    )
    return {
        "session_id": session_id,
        "scenario": scenario.to_public(),
        "opening": {
            "kanji": scenario.opening_line_ja,
            "hiragana": scenario.opening_line_hiragana,
            "english": scenario.opening_line_english,
            "suggestion": scenario.opening_suggestion,
        },
    }


@app.get("/api/sessions")
def get_sessions() -> dict:
    return {"sessions": db.list_sessions()}


@app.get("/api/sessions/{session_id}")
def get_session_detail(session_id: int) -> dict:
    session = _session_or_404(session_id)
    return {
        "session": session,
        "messages": db.get_messages(session_id),
        "summary": db.get_summary(session_id),
    }


@app.post("/api/sessions/{session_id}/turn")
def take_turn(session_id: int, req: TurnRequest) -> dict:
    session = _session_or_404(session_id)
    scenario = scenarios.get_scenario(session["scenario_id"])
    if not scenario:
        raise HTTPException(status_code=404, detail="Unknown scenario")

    user_english = speech.translate_to_english(req.text)
    db.add_message(session_id, role="user", kanji=req.text, english=user_english)

    history = _history_for(session_id)
    turn = conversation.next_turn(scenario, history[:-1], req.text)

    db.add_message(
        session_id,
        role="assistant",
        kanji=turn["reply_kanji"],
        hiragana=turn["reply_hiragana"],
        english=turn["reply_english"],
        goal_note=turn.get("goal_note", ""),
    )
    if turn.get("goal_reached"):
        db.set_goal_reached(session_id, True)

    return {
        "user": {"japanese": req.text, "english": user_english},
        "reply": turn,
    }


@app.post("/api/sessions/{session_id}/end")
def end_session(session_id: int) -> dict:
    _session_or_404(session_id)
    db.end_session(session_id)
    return {"ok": True}


@app.post("/api/sessions/{session_id}/summary")
def make_summary(session_id: int) -> dict:
    _session_or_404(session_id)
    content = summary_mod.generate_summary(session_id)
    return {"summary": content}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(config.WEB_DIR / "index.html")


# Serve the frontend static assets (index.html, styles.css, app.js).
config.WEB_DIR.mkdir(parents=True, exist_ok=True)
app.mount("/static", StaticFiles(directory=config.WEB_DIR), name="static")
