# Lesson 0 — Enter the Arena

**Goal:** Prepare your computer and understand what your guide is about to do.

## What happens
Your guide inspects your system (it installs nothing without asking), sets up a
Python environment, and installs the app's dependencies. You watch and learn to
recognize the commands.

## Steps (your guide runs these for you)
1. Run the read-only system check:
   ```bash
   python3 scripts/doctor.py
   ```
2. Review the short setup plan your guide proposes. Approve it.
3. Let your guide create the environment and install dependencies:
   ```bash
   python3 scripts/bootstrap.py
   ```
4. Confirm everything is in order:
   ```bash
   .venv/bin/python scripts/verify_setup.py
   ```

## Victory
`verify_setup.py` reports **all checks passed**.

## Concepts (optional)
- `concepts/what_is_a_terminal.md`
- `concepts/what_is_a_server.md`

## Next
Lesson 1 — Inspect the Camp.
