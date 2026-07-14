"""Pydantic request/response models for the API."""

from pydantic import BaseModel


class TTSRequest(BaseModel):
    text: str
    voice: str | None = None


class StartSessionRequest(BaseModel):
    scenario_id: str


class TurnRequest(BaseModel):
    text: str  # the learner's transcribed Japanese
