# Challenge: language_experiments — The Prompt Playground

Where does an AI tutor's "personality" come from? Mostly from its **prompt** — the
instructions it's given. This sandbox lets you feel that connection without an API
key and without changing the real app.

## Run it
```bash
cd challenges/language_experiments
../../.venv/bin/python prompt_playground.py
```
It prints the prompt your current settings would produce.

## Experiment
Open `prompt_playground.py` and change the settings at the top:
- Switch `LANGUAGE` to French or Spanish.
- Make the `TUTOR_STYLE` strict, silly, or formal.
- Change the `SCENARIO`.
- Flip `ALWAYS_END_WITH_A_QUESTION` to `False`.

Run it again after each change and read the resulting prompt.

## Why this matters
When you're ready, the same idea lives for real in
`apps/japanese_conversation/app/conversation.py`. Changing that prompt changes how
the actual tutor behaves.

## Victory
You've produced at least two clearly different prompts by changing the settings.
