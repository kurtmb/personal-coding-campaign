"""Tests for the Japanese conversation app that need no API key or network.

Run from this app's folder:
    cd apps/japanese_conversation && ../../.venv/bin/python -m pytest
"""

from app.main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_health():
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.json()["status"] == "ok"


def test_scenarios_listed():
    res = client.get("/api/scenarios")
    assert res.status_code == 200
    scenarios = res.json()["scenarios"]
    assert len(scenarios) >= 5
    assert any(s["id"] == "restaurant" for s in scenarios)
