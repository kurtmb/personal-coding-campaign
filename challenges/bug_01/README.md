# Challenge: bug_01 — The Broken Thermometer

A small temperature converter is misbehaving. Your job is to fix it. This is
completely separate from the Japanese app — you can't break anything important here.

## Reproduce it
```bash
cd challenges/bug_01
../../.venv/bin/python -m pytest
```
You'll see failing tests. Read the failure output carefully.

## The debugging loop
1. **Reproduce** — run the test, watch it fail.
2. **Read** the error — what value did it expect, and what did it get?
3. **Hypothesize** — what could cause that difference?
4. **Inspect** — open `temperature.py` and look at `celsius_to_fahrenheit`.
5. **Fix** — make one small change.
6. **Verify** — run the test again.

## Hints (peek only if stuck)
- 0 °C should be 32 °F, but the code returns 0. What's the gap between them?
- Compare the code to the correct formula written in the docstring.
- The fix is a single small addition.

## Victory
All tests in this folder **pass**. Then move on to Lesson 5.
