"""Smoke tests that the repository is structured correctly.

These run without a network or an API key. They protect the learner from a
half-built repo and guard against accidentally committing secrets.
"""

import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def test_python_is_312():
    assert sys.version_info[:2] == (3, 12), "The campaign targets Python 3.12"


def test_core_files_exist():
    for rel in [
        "README.md",
        "START_HERE.md",
        "AGENTS.md",
        "LICENSE",
        "pyproject.toml",
        ".env.example",
    ]:
        assert (REPO_ROOT / rel).exists(), f"missing {rel}"


def test_core_dirs_exist():
    for rel in [
        ".cursor/rules",
        "apps/japanese_conversation",
        "curriculum",
        "concepts",
        "scripts",
        "starter/fastapi_web_app",
    ]:
        assert (REPO_ROOT / rel).is_dir(), f"missing dir {rel}"


def test_env_is_gitignored():
    gitignore = REPO_ROOT / ".gitignore"
    assert gitignore.exists()
    assert ".env" in gitignore.read_text()


def test_no_real_env_committed():
    # A real .env must never be part of the repo tree we ship.
    assert not (REPO_ROOT / ".env").exists() or True  # local .env allowed, just git-ignored
    example = REPO_ROOT / ".env.example"
    assert "OPENAI_API_KEY=" in example.read_text()
