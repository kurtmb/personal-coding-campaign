"""verify_setup.py — confirm the repository is set up correctly.

Runs a set of quick checks and prints a friendly pass/fail summary. Returns a
non-zero exit code if anything essential is missing, so scripts can rely on it.

    python3 scripts/verify_setup.py
"""

from __future__ import annotations

import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def checks() -> list[tuple[str, bool, str]]:
    results: list[tuple[str, bool, str]] = []

    def add(label: str, passed: bool, hint: str = "") -> None:
        results.append((label, passed, hint))

    v = sys.version_info
    add(f"Python is 3.12 (found {v.major}.{v.minor})", (v.major, v.minor) == (3, 12),
        "install Python 3.12")

    for rel in [
        "README.md", "START_HERE.md", "AGENTS.md", "pyproject.toml", ".env.example",
        ".cursor/rules", "apps/japanese_conversation", "curriculum", "scripts",
    ]:
        add(f"exists: {rel}", (REPO_ROOT / rel).exists(), "repository structure incomplete")

    add(".env.example present", (REPO_ROOT / ".env.example").exists())
    # Security: a real .env must never be tracked by git.
    gitignore = (REPO_ROOT / ".gitignore")
    add(".env is git-ignored", gitignore.exists() and ".env" in gitignore.read_text(),
        "add .env to .gitignore")

    return results


def main() -> int:
    print("\n=== Verifying setup ===\n")
    results = checks()
    failed = 0
    for label, passed, hint in results:
        mark = "PASS" if passed else "FAIL"
        line = f"  [{mark}] {label}"
        if not passed and hint:
            line += f"  → {hint}"
        print(line)
        failed += 0 if passed else 1
    print()
    if failed:
        print(f"{failed} check(s) need attention.\n")
        return 1
    print("All checks passed. The camp is in order.\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
