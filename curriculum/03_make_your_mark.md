# Lesson 3 — Make Your Mark

**Goal:** Make one visible change to the app and see it in the browser.

## What happens
You choose **one** small, tightly-scoped change. Your guide shows you the file(s)
involved and explains *why* they control that behavior — then you make the change
together and refresh the page.

## Choose one
1. **Change a greeting or the app's title.** *(easiest)*
   - Files: `apps/japanese_conversation/web/index.html`
2. **Change the tutor's proficiency level.**
   - File: `apps/japanese_conversation/app/config.py` → `LEVEL_LABEL`
3. **Add a new conversation scenario** (e.g. a coffee shop).
   - File: `apps/japanese_conversation/app/scenarios.py` (copy an existing
     `Scenario(...)`, change its text, add it to `ALL_SCENARIOS`).

## Steps
1. Tell your guide which change you want.
2. Let it show you the file **before** editing.
3. Make the change; save.
4. Refresh http://127.0.0.1:8000 (or restart the app for backend changes).

## Victory
Your change is visible in the browser.

## Next
Lesson 4 — Face the First Opponent.
