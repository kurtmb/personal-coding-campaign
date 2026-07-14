# The Personal Coding Campaign

> Turn Cursor into a patient coding teacher. Start by running a real,
> AI-powered **Japanese conversation app** — then modify it, debug a challenge,
> save your work with Git, and generate a second app of your own.

Built for bright, curious beginners with little command-line, Git, or web-dev
experience. You do **not** need to understand the whole arena before entering it.

---

## Get started in Cursor

**1. Install Cursor** → https://cursor.com

**2. ⚡ One-click start** — open this link to pre-fill the starting prompt in Cursor:

[**▶ Open in Cursor**](https://cursor.com/link/prompt?text=Explore%20the%20repository%20at%20https%3A%2F%2Fgithub.com%2Fkurtmb%2Fpersonal-coding-campaign%20and%20explain%20what%20it%20is.%20Ask%20me%20no%20more%20than%20three%20onboarding%20questions%2C%20then%2C%20if%20appropriate%20for%20my%20system%2C%20ask%20permission%20to%20clone%20and%20open%20it%20locally.%20Once%20open%2C%20read%20START_HERE.md%20and%20AGENTS.md%20before%20making%20changes.)

Cursor will open with the prompt ready — you just review it and press Enter.
(Deeplinks never run automatically; you're always in control.)

**Or do it by hand:** open the repo below in Cursor, then paste this prompt into the Agent:

```
Explore this repository and explain what it is. Ask me no more than three
onboarding questions. If it is appropriate for my system, ask permission to
clone it and open it locally. Once it is open, read START_HERE.md and AGENTS.md
before making changes.
```

**Repository:** https://github.com/kurtmb/personal-coding-campaign

That's it. Your AI guide takes over from there: it inspects your computer, sets up
the environment, helps you add your own API key safely, and launches the app.

<details>
<summary>Scan to open the repo on another device</summary>

![QR code linking to the repository](assets/repo-qr.png)

</details>

---

## What you'll do
1. **Enter the Arena** — your guide prepares your computer.
2. **Speak Across Empires** — run the app and have a real Japanese conversation.
3. **Make Your Mark** — change something and watch it update in the browser.
4. **Face a Bug** — fix an isolated challenge (the main app keeps working).
5. **Record the Victory** — save your work with Git.
6. **Build Your Own Province** — generate a second small app.

## What's inside
- `apps/japanese_conversation/` — the working app (FastAPI + a simple web page).
- `curriculum/` — the guided lessons.
- `concepts/` — short "what is a…" explainers (terminal, Git, API, agent, server, LLMs).
- `challenges/` — safe sandboxes with deliberate bugs to practice on.
- `scripts/` — helpers your guide runs for you (setup, checks, running the app).
- `starter/` — the template used to generate your second app.

## Requirements
- **Python 3.12** (your guide will check for it and help if it's missing)
- **Google Chrome** (the Japanese app uses the browser microphone)
- Your **own** OpenAI API key ([get one here](https://platform.openai.com/api-keys))

## Prefer to do it manually?

**macOS / Linux:**
```bash
python3 -m venv .venv
.venv/bin/python -m pip install -e ".[dev]"
cp .env.example .env          # then paste your key into .env
.venv/bin/python scripts/run_japanese_app.py
```

**Windows (PowerShell):**
```powershell
py -3.12 -m venv .venv
.venv\Scripts\python -m pip install -e ".[dev]"
copy .env.example .env         # then paste your key into .env
.venv\Scripts\python scripts\run_japanese_app.py
```

## Safety
You always use **your own** API key. It lives only in a git-ignored `.env` file and
is never displayed, logged, or committed. See `.cursor/rules/30-security.mdc`.

## License
[MIT](LICENSE) © 2026 Kurt
