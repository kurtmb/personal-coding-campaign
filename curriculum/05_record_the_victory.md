# Lesson 5 — Record the Victory

**Goal:** Learn the smallest useful Git workflow and save your work.

## What happens
You'll save a snapshot (a **commit**) of the changes you made. Your guide explains
each command before running it, and you approve the diff and the commit message.

## Steps
1. See what changed:
   ```bash
   git status
   git diff
   ```
2. Stage the changes you want to keep:
   ```bash
   git add -A
   ```
3. Save the snapshot with a short message:
   ```bash
   git commit -m "Make my first change to the Japanese app"
   ```

You review and approve both the diff and the message. Pushing to GitHub, pull
requests, and branching come later — this lesson is just about a safe local save.

## Victory
`git log` shows your new **commit**.

## Concepts (optional)
- `concepts/what_is_git.md`

## Next
Lesson 6 — Command the Legion.
