# How do language models work?

A **large language model** (LLM) is a program trained on enormous amounts of text.
Its core skill is simple to state: given some text, predict what comes next. Do
that repeatedly and you get fluent sentences, answers, translations, and dialogue.

A few useful ideas:
- **Tokens**: the model reads and writes in chunks called tokens (roughly parts of
  words). Requests and responses are measured in tokens.
- **Context**: the model only "knows" what's in the text you send it right now
  (plus its training). That's why our app resends the whole conversation each turn.
- **Prompts**: the instructions and context you give it. Better prompts → better
  answers.
- **It can be wrong**: it predicts plausible text, not verified truth. Check
  important facts.

## Why this matters
Knowing that the model needs the conversation history and clear instructions
explains why the app is built the way it is — and how to improve its behavior.

## See it in this repo
The tutor's behavior comes from the prompt in
`apps/japanese_conversation/app/conversation.py`. Change the prompt, change the tutor.
