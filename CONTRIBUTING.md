# Contributing

Thanks for your interest! This project is first and foremost a **learning
repository**. It's meant to be forked, tinkered with, and made your own.

## If you're a learner
You don't need to "contribute" in the traditional sense — just fork the repo and
experiment. Break things in the `challenges/` folder freely; the main app in
`apps/japanese_conversation/` is meant to keep working.

## If you'd like to improve the campaign
1. Fork the repository and create a branch.
2. Keep changes small and focused (one idea per pull request).
3. Run the checks before opening a PR:
   ```bash
   .venv/bin/python -m pytest
   .venv/bin/python -m ruff check .
   ```
4. Never commit a real API key. `.env` is git-ignored — keep it that way.
5. Be kind in issues and reviews. Beginners read this repo.

## Ground rules
- No secrets in the repo, ever (keys, tokens, personal data).
- Prefer clear, beginner-readable code over clever code.
- Keep the standard stack: Python 3.12, FastAPI, Jinja2, vanilla HTML/CSS/JS.
