"""create_app.py — generate a new small web app from the starter scaffold.

Your guide gathers the details conversationally, then calls this. It copies
`starter/fastapi_web_app`, rewrites the app's identity, writes an APP_BRIEF.md,
and verifies the new app's tests pass so it works *before* you customize it.

    python3 scripts/create_app.py --name travel_quiz \
        --display "Travel Vocabulary Quiz" \
        --description "Practice travel words." --language en

Omit flags to be prompted interactively.
"""

from __future__ import annotations

import argparse
import platform
import re
import shutil
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
STARTER = REPO_ROOT / "starter" / "fastapi_web_app"
APPS_DIR = REPO_ROOT / "apps"


def _slug(name: str) -> str:
    return re.sub(r"[^a-z0-9_]+", "_", name.strip().lower()).strip("_")


def _rewrite_identity(target: Path, *, app_name: str, display_name: str,
                      description: str, requires_openai: bool, language: str) -> None:
    cfg = target / "app" / "config.py"
    text = cfg.read_text()
    repl = {
        "APP_NAME": f'"{app_name}"',
        "DISPLAY_NAME": f'"{display_name}"',
        "DESCRIPTION": f'"{description}"',
        "INTERFACE_LANGUAGE": f'"{language}"',
        "REQUIRES_OPENAI": "True" if requires_openai else "False",
    }
    for key, value in repl.items():
        text = re.sub(rf"^{key} = .*$", f"{key} = {value}", text, count=1, flags=re.M)
    cfg.write_text(text)

    readme = target / "README.md"
    if readme.exists():
        readme.write_text(f"# {display_name}\n\n{description}\n\n"
                          "Generated from the Personal Coding Campaign starter. "
                          "Run with `python run.py`; test with `python -m pytest`.\n")


def _write_brief(target: Path, *, display_name: str, description: str) -> None:
    (target / "APP_BRIEF.md").write_text(
        f"# App Brief — {display_name}\n\n"
        f"- **Purpose:** {description}\n"
        "- **User:** (describe who this is for)\n"
        "- **First feature:** (the one thing to build first)\n"
        "- **Boundaries:** Keep it small and runnable. Add one feature at a time.\n"
    )


def _venv_python() -> Path:
    if platform.system() == "Windows":
        return REPO_ROOT / ".venv" / "Scripts" / "python.exe"
    return REPO_ROOT / ".venv" / "bin" / "python"


def _verify(target: Path) -> int:
    py = sys.executable
    venv_py = _venv_python()
    if venv_py.exists():
        py = str(venv_py)
    print(f"\nVerifying the new app ({target.name}) ...")
    return subprocess.run([py, "-m", "pytest", "-q"], cwd=target).returncode


def create_app(app_name: str, display_name: str, description: str,
               requires_openai: bool = False, interface_language: str = "en",
               verify: bool = True) -> Path:
    app_name = _slug(app_name)
    if not app_name:
        raise ValueError("app_name is empty after slugifying")
    target = APPS_DIR / app_name
    if target.exists():
        raise FileExistsError(f"{target} already exists")

    shutil.copytree(
        STARTER, target,
        ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".gitkeep", ".pytest_cache"),
    )
    _rewrite_identity(target, app_name=app_name, display_name=display_name,
                      description=description, requires_openai=requires_openai,
                      language=interface_language)
    _write_brief(target, display_name=display_name, description=description)

    if verify and _verify(target) != 0:
        print("Warning: the generated app's tests did not pass. Take a look above.")
    print(f"\nCreated apps/{app_name}. Run it: python apps/{app_name}/run.py\n")
    return target


def _prompt(label: str, default: str = "") -> str:
    suffix = f" [{default}]" if default else ""
    return input(f"{label}{suffix}: ").strip() or default


def main() -> int:
    p = argparse.ArgumentParser(description="Generate a new app from the starter.")
    p.add_argument("--name")
    p.add_argument("--display")
    p.add_argument("--description")
    p.add_argument("--language", default="en")
    p.add_argument("--requires-openai", action="store_true")
    p.add_argument("--no-verify", action="store_true")
    args = p.parse_args()

    name = args.name or _prompt("App name (letters/underscores)", "my_app")
    display = args.display or _prompt("Display name", name.replace("_", " ").title())
    description = args.description or _prompt("One-line description", "A small web app.")

    create_app(name, display, description,
               requires_openai=args.requires_openai,
               interface_language=args.language,
               verify=not args.no_verify)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
