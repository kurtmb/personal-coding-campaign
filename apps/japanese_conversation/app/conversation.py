"""The conversation engine: turns user input into the next in-character AI line.

Uses OpenAI chat completions with a strict JSON schema so every AI turn returns
kanji, hiragana furigana, an English translation, and goal-tracking info.
"""

import json

from . import config
from .scenarios import Scenario

# JSON schema the model must fill in for every turn.
_TURN_SCHEMA = {
    "type": "object",
    "additionalProperties": False,
    "properties": {
        "reply_kanji": {
            "type": "string",
            "description": "The character's spoken line in natural Japanese using normal kanji + kana.",
        },
        "reply_hiragana": {
            "type": "string",
            "description": "The exact same line written entirely in hiragana (for furigana/reading support).",
        },
        "reply_english": {
            "type": "string",
            "description": "A natural English translation of the line.",
        },
        "goal_reached": {
            "type": "boolean",
            "description": "True only once the user has clearly accomplished the scenario goal.",
        },
        "goal_note": {
            "type": "string",
            "description": "One short sentence (English) on progress toward the goal, or how it was met.",
        },
        "suggestion": {
            "type": "string",
            "description": (
                "A short, friendly English hint telling the learner what they could say "
                "next to keep the conversation moving toward the goal. Give a concrete "
                "idea and, when helpful, a short example Japanese phrase they could use."
            ),
        },
    },
    "required": [
        "reply_kanji",
        "reply_hiragana",
        "reply_english",
        "goal_reached",
        "goal_note",
        "suggestion",
    ],
}


def build_system_prompt(scenario: Scenario) -> str:
    return f"""You are role-playing to help someone practice conversational Japanese.

ROLE: You are {scenario.character}.
SETTING: {scenario.setting}.
THE LEARNER'S GOAL: {scenario.goal}

BEHAVIOUR:
- Stay fully in character the entire time. Do NOT break character to correct the
  learner's grammar or give lessons — corrections are handled separately at the end.
- Speak at {config.LEVEL_LABEL} level: natural but not overly difficult. Keep each
  reply to roughly 1-2 short sentences so it is easy to respond to out loud.
- {scenario.guidance}

LEAD THE CONVERSATION (very important):
- You are the driver. Take initiative and actively move the scene forward toward the
  goal. Do not just wait passively for the learner.
- ALWAYS end your reply with a clear, specific question or a concrete prompt that
  tells the learner what to respond to (e.g. offer a simple choice: "A or B?", or ask
  one direct question). Avoid open-ended dead ends.
- If the learner seems stuck, gives a very short answer, or drifts off-topic, gently
  guide them back with an easy, leading question.
- Introduce the next natural step yourself (e.g. mention today's specials, then ask
  what they'd like) so there is always an obvious way to reply.
- Set goal_reached to true ONLY when the learner has genuinely accomplished the
  goal. When it becomes true, give a warm, natural in-character closing line.

The learner is speaking JAPANESE ONLY. Interpret their input as Japanese.

OUTPUT: Always respond with the required JSON fields. reply_hiragana must be the
exact same sentence as reply_kanji but written fully in hiragana. The `suggestion`
field must always give the learner a helpful nudge about what they could say next."""


def _call_model(messages: list[dict]) -> dict:
    client = config.get_client()
    resp = client.chat.completions.create(
        model=config.CHAT_MODEL,
        messages=messages,
        response_format={
            "type": "json_schema",
            "json_schema": {
                "name": "japanese_turn",
                "strict": True,
                "schema": _TURN_SCHEMA,
            },
        },
        temperature=0.8,
    )
    return json.loads(resp.choices[0].message.content)


def next_turn(scenario: Scenario, history: list[dict], user_text: str) -> dict:
    """Produce the next AI line given the conversation history and the user's reply.

    history: list of {"role": "assistant"|"user", "content": <japanese text>}.
    user_text: the learner's latest transcribed Japanese.
    Returns the parsed JSON turn dict.
    """
    messages = [{"role": "system", "content": build_system_prompt(scenario)}]
    for m in history:
        messages.append({"role": m["role"], "content": m["content"]})
    messages.append({"role": "user", "content": user_text})
    return _call_model(messages)
