"""End-of-session feedback summary generation.

The scene stays fully in character during play; this module produces the
after-the-fact coaching the learner asked to receive at the end.
"""

from . import config, db
from .scenarios import get_scenario


def _build_transcript(messages: list[dict]) -> str:
    lines = []
    for m in messages:
        who = "Waiter/AI" if m["role"] == "assistant" else "Learner"
        lines.append(f"{who}: {m['kanji']}")
    return "\n".join(lines)


def generate_summary(session_id: int) -> str:
    session = db.get_session(session_id)
    if not session:
        raise ValueError("Session not found")

    scenario = get_scenario(session["scenario_id"])
    messages = db.get_messages(session_id)
    transcript = _build_transcript(messages)
    goal = scenario.goal if scenario else "(unknown goal)"
    goal_reached = bool(session["goal_reached"])

    client = config.get_client()
    system = (
        "You are a supportive Japanese tutor reviewing a role-play conversation a "
        f"learner just finished. The learner is at {config.LEVEL_LABEL} level. "
        "Give concise, encouraging feedback in English (with Japanese examples where "
        "useful). Use Markdown with these sections: "
        "**What went well**, **Corrections & suggestions** (quote what they said and "
        "show a more natural version), **Useful vocabulary/phrases**, and "
        "**Goal outcome**. Keep it focused and not overwhelming."
    )
    user = (
        f"Scenario goal: {goal}\n"
        f"Goal reached: {'yes' if goal_reached else 'no'}\n\n"
        f"Transcript (Learner lines are what to evaluate):\n{transcript}"
    )
    resp = client.chat.completions.create(
        model=config.CHAT_MODEL,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        temperature=0.4,
    )
    content = (resp.choices[0].message.content or "").strip()
    db.save_summary(session_id, content)
    return content
