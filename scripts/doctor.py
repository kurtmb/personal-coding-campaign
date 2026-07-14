"""doctor.py — inspect the learner's system. READ-ONLY: installs nothing.

Run this first. It reports what's present so your guide can propose a setup plan.

    python3 scripts/doctor.py
"""

from __future__ import annotations

import platform
import shutil
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def _ok(label: str, detail: str = "") -> None:
    print(f"  [ok]   {label}" + (f" — {detail}" if detail else ""))


def _miss(label: str, detail: str = "") -> None:
    print(f"  [ ! ]  {label}" + (f" — {detail}" if detail else ""))


def _run(cmd: list[str]) -> str | None:
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=15)
        return (out.stdout or out.stderr).strip() or None
    except Exception:
        return None


def check_python() -> None:
    v = sys.version_info
    label = f"Python {v.major}.{v.minor}.{v.micro}"
    if (v.major, v.minor) == (3, 12):
        _ok(label, "3.12 as recommended")
    else:
        _miss(label, "the campaign targets Python 3.12")
    # Also look for an explicit python3.12 on PATH.
    if shutil.which("python3.12"):
        _ok("python3.12 on PATH", shutil.which("python3.12"))
    else:
        _miss("python3.12 on PATH", "not found (the current interpreter may still be 3.12)")


def check_tool(name: str, cmd: list[str], why: str) -> None:
    path = shutil.which(name)
    if path:
        _ok(name, (_run(cmd) or path).splitlines()[0])
    else:
        _miss(name, f"not found — {why}")


def check_package_managers() -> None:
    system = platform.system()
    candidates = {
        "Darwin": ["brew"],
        "Linux": ["apt", "apt-get", "dnf", "pacman", "brew"],
        "Windows": ["winget", "choco", "scoop"],
    }.get(system, [])
    found = [c for c in candidates if shutil.which(c)]
    if found:
        _ok("package manager(s)", ", ".join(found))
    else:
        _miss("package manager", f"none of {candidates} found for {system}")


def check_repo_state() -> None:
    if (REPO_ROOT / ".git").exists():
        _ok("repository", "this folder is a git repo")
    else:
        _miss("repository", "no .git here — is the repo cloned/opened?")

    venv = REPO_ROOT / ".venv"
    if venv.exists():
        _ok(".venv", "virtual environment exists")
        py = venv / ("Scripts/python.exe" if platform.system() == "Windows" else "bin/python")
        if py.exists():
            probe = _run([str(py), "-c", "import fastapi, openai, uvicorn; print('deps ok')"])
            (_ok if probe == "deps ok" else _miss)("dependencies", probe or "not installed yet")
    else:
        _miss(".venv", "not created yet (bootstrap will make it)")

    env = REPO_ROOT / ".env"
    example = REPO_ROOT / ".env.example"
    _ok(".env.example", "present") if example.exists() else _miss(".env.example", "missing")
    if env.exists():
        _ok(".env", "present (your key is configured)")
    else:
        _miss(".env", "not created yet — copy from .env.example and add your key")


def main() -> None:
    print("\n=== Personal Coding Campaign — system check (read-only) ===\n")
    print(f"Operating system : {platform.system()} {platform.release()} ({platform.machine()})")
    print(f"Shell            : {__import__('os').environ.get('SHELL') or __import__('os').environ.get('COMSPEC', 'unknown')}")
    print()
    print("Toolchain:")
    check_python()
    check_tool("git", ["git", "--version"], "needed to save your work")
    check_package_managers()
    print()
    print("Repository:")
    check_repo_state()
    print("\nNothing was installed or changed. Share this report with your guide.\n")


if __name__ == "__main__":
    main()
