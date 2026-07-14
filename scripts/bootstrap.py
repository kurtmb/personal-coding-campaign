"""bootstrap.py — create the environment and install dependencies.

Idempotent: safe to run more than once. Your guide runs this for you *after* you
approve it. It never installs system-level software (that needs your permission
and a package manager).

Steps:
  1. Create the root .venv (if missing).
  2. Upgrade pip.
  3. Install the project + dev dependencies from pyproject.toml.
  4. Run verify_setup.py.

    python3 scripts/bootstrap.py
"""

from __future__ import annotations

import platform
import subprocess
import venv
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
VENV_DIR = REPO_ROOT / ".venv"


def venv_python() -> Path:
    if platform.system() == "Windows":
        return VENV_DIR / "Scripts" / "python.exe"
    return VENV_DIR / "bin" / "python"


def run(cmd: list[str]) -> None:
    print(f"  $ {' '.join(cmd)}")
    subprocess.run(cmd, check=True)


def main() -> int:
    print("\n=== Bootstrapping the campaign environment ===\n")

    if not VENV_DIR.exists():
        print("Creating virtual environment at .venv ...")
        venv.EnvBuilder(with_pip=True).create(VENV_DIR)
    else:
        print(".venv already exists — reusing it.")

    py = str(venv_python())
    run([py, "-m", "pip", "install", "--upgrade", "pip"])
    print("\nInstalling project + dev dependencies (this can take a minute) ...")
    run([py, "-m", "pip", "install", "-e", ".[dev]"])

    print("\nVerifying ...")
    result = subprocess.run([py, str(REPO_ROOT / "scripts" / "verify_setup.py")])
    if result.returncode == 0:
        print("\nEnvironment ready. Python stands armed and prepared.\n")
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
