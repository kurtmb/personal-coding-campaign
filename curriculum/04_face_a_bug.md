# Lesson 4 — Face the First Opponent

**Goal:** Debug an isolated problem — and learn the debugging loop.

## Important
This challenge lives in `challenges/bug_01/`, completely **separate** from the
Japanese app. Nothing you do here can break the working app. You can skip this
lesson entirely and the app still runs.

## The debugging loop
1. **Reproduce** the problem (run the test, watch it fail).
2. **Read** the error message carefully.
3. **Form a hypothesis** about the cause.
4. **Inspect** the relevant code.
5. **Make a small fix.**
6. **Verify** with the test.

## Steps
1. Run the failing test:
   ```bash
   cd challenges/bug_01
   ../../.venv/bin/python -m pytest
   ```
2. Read the failure. Ask your guide to help you form a hypothesis (don't let it
   just fix everything — this one is for *you* to solve, with coaching).
3. Fix the bug in `challenges/bug_01/`.
4. Re-run the test.

## Victory
The challenge test **passes**.

## Next
Lesson 5 — Record the Victory.
