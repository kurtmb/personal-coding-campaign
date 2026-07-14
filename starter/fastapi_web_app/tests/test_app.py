"""Basic tests for the starter app — no network or API key required."""

from app.main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_health():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["status"] == "ok"


def test_homepage_renders():
    res = client.get("/")
    assert res.status_code == 200
    assert "<h1>" in res.text
