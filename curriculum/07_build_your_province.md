# Lesson 7 — Build Your Own Province

**Goal:** Generate a second small web app and give it one custom feature.

## What happens
You pick a contained idea, and your guide runs the app generator to scaffold a new,
working FastAPI app. Then you add one feature of your own.

## Pick one idea
- A multilingual phrase trainer
- A travel vocabulary quiz
- A dinner-party conversation generator
- A personal reading tracker
- A cultural trivia game
- A daily journal-prompt tool

## Steps
1. Tell your guide your idea. It will gather a name, display name, and description.
2. It runs the generator:
   ```bash
   python3 scripts/create_app.py --name my_idea --display "My Idea" \
       --description "What it does."
   ```
3. The generator copies the starter, sets the identity, writes `APP_BRIEF.md`, and
   verifies the new app's tests pass.
4. Run your new app:
   ```bash
   python3 apps/my_idea/run.py     # opens on http://127.0.0.1:8001
   ```
5. Add **one** custom feature (use the Lesson 6 cycle).

## Victory
You have a **second functioning local app** with at least one custom feature.

## The campaign is won
You inspected the terrain, equipped yourself, ran real software, changed it,
debugged, saved your work, and built something new. Go build your own provinces.
