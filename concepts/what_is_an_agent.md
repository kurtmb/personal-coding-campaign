# What is an agent?

An **agent** is an AI that doesn't just answer a question — it can take actions,
observe the results, and decide what to do next. It works in a loop:

1. **Think** — decide what to do.
2. **Act** — run a tool (read a file, run a command, call an API).
3. **Observe** — look at the result.
4. Repeat until the goal is done.

The AI guiding you through this repository (in Cursor) is an agent: it inspects
your system, runs setup commands, edits files, and checks its own work.

## Why this matters
Understanding the think–act–observe loop helps you direct the agent well: give it
a clear goal, let it inspect first, review its plan, and check the result.

## See it in this repo
Lesson 6 ("Command the Legion") is all about directing the agent deliberately
instead of just accepting its first suggestion.
