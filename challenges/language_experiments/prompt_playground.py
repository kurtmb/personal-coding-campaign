"""A safe playground for shaping how an AI tutor behaves — no API key needed.

Editing this file changes NOTHING about the Japanese app. It just builds a prompt
from the settings below and prints it, so you can see how instructions turn into a
tutor's personality.

Run it:
    ../../.venv/bin/python prompt_playground.py     # (or: python3 prompt_playground.py)
"""

# --- Edit these freely ---
LANGUAGE = "Japanese"
SCENARIO = "ordering food at a small restaurant"
TUTOR_STYLE = "warm, patient, and encouraging"
LEARNER_LEVEL = "upper-beginner"
ALWAYS_END_WITH_A_QUESTION = True
# -------------------------


def build_prompt() -> str:
    lines = [
        f"You are a {TUTOR_STYLE} {LANGUAGE} conversation tutor.",
        f"The learner is at an {LEARNER_LEVEL} level.",
        f"Play out this scenario: {SCENARIO}.",
        "Speak only in the target language, at a pace the learner can follow.",
    ]
    if ALWAYS_END_WITH_A_QUESTION:
        lines.append("Always end your reply with one clear question to keep things moving.")
    return "\n".join(f"- {line}" for line in lines)


if __name__ == "__main__":
    print("\n=== The prompt your settings would produce ===\n")
    print(build_prompt())
    print(
        "\nTip: change the settings at the top of this file and run it again. "
        "Notice how small wording changes would change the tutor's behavior.\n"
    )
