"""Verify that scripts/create_app.py generates a correct app from the starter.

We import the generator by path (scripts/ is not a package) and generate into a
temporary directory, so this never touches the real apps/ folder.
"""

import importlib.util
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def _load_generator():
    path = REPO_ROOT / "scripts" / "create_app.py"
    spec = importlib.util.spec_from_file_location("create_app_mod", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_generates_app_into_tmp(tmp_path):
    gen = _load_generator()
    gen.APPS_DIR = tmp_path  # redirect output away from the real apps/ folder

    target = gen.create_app(
        "Test Gen App!",  # exercises slugify
        "Test Gen App",
        "A generated test app.",
        verify=False,
    )

    assert target == tmp_path / "test_gen_app"
    for rel in ["app/main.py", "app/config.py", "templates/index.html",
                "static/styles.css", "tests/test_app.py", "run.py", "APP_BRIEF.md"]:
        assert (target / rel).exists(), f"missing {rel}"

    config = (target / "app" / "config.py").read_text()
    assert 'APP_NAME = "test_gen_app"' in config
    assert 'DISPLAY_NAME = "Test Gen App"' in config
    assert 'DESCRIPTION = "A generated test app."' in config

    brief = (target / "APP_BRIEF.md").read_text()
    assert "Test Gen App" in brief
