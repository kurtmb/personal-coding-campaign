"""Scenario definitions for the conversation app.

Scenarios are data-driven so more can be added easily. Each scenario gives the
AI a character to play and a concrete goal to steer the user toward. The
restaurant scenario is fully authored; the others are structured starters that
can be fleshed out the same way.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Scenario:
    id: str
    title_en: str
    title_ja: str
    emoji: str
    description: str          # short blurb shown in the UI
    character: str            # who the AI plays (English, for the system prompt)
    setting: str              # where it takes place (for the system prompt)
    goal: str                 # what the user must accomplish to "win"
    opening_line_ja: str      # the AI's first spoken line (kanji)
    opening_line_hiragana: str
    opening_line_english: str
    opening_suggestion: str = ""  # English hint for how the learner can reply first
    guidance: str = ""        # extra role/behaviour notes for the system prompt

    def to_public(self) -> dict:
        """Fields safe to expose to the frontend (no full prompt internals)."""
        return {
            "id": self.id,
            "title_en": self.title_en,
            "title_ja": self.title_ja,
            "emoji": self.emoji,
            "description": self.description,
            "goal": self.goal,
        }


RESTAURANT = Scenario(
    id="restaurant",
    title_en="Ordering at a Restaurant",
    title_ja="レストランで注文",
    emoji="🍜",
    description="A waiter greets you and takes your order. Order a full meal in Japanese.",
    character="a friendly but slightly busy waiter (店員) at a casual Japanese restaurant",
    setting="a casual sit-down restaurant in Japan at dinner time",
    goal="Successfully place a complete order: at least one main dish and one drink, and confirm the order with the waiter.",
    opening_line_ja="いらっしゃいませ！こんばんは。何名様ですか？",
    opening_line_hiragana="いらっしゃいませ！こんばんは。なんめいさまですか？",
    opening_line_english="Welcome! Good evening. How many people are in your party?",
    opening_suggestion='Tell the waiter how many people you are, e.g. 「二人です。」("Two people.")',
    guidance=(
        "Play the waiter naturally. Start by seating the customer, then present or "
        "mention the menu, take their order, and occasionally ask a natural follow-up "
        "question (e.g. drink size, spiciness, whether they want a set meal) or show "
        "mild, realistic confusion if the customer's request is ambiguous. Keep it "
        "light and encouraging. Once they have ordered at least one main dish and one "
        "drink and confirmed, repeat the order back and mark the goal reached."
    ),
)


# Structured starters — same shape, to be fleshed out in Step 13.
CONVENIENCE_STORE = Scenario(
    id="convenience_store",
    title_en="At the Convenience Store",
    title_ja="コンビニで買い物",
    emoji="🏪",
    description="Pay at the register, ask for a bag, and handle small talk with the clerk.",
    character="a polite convenience store clerk (店員)",
    setting="a Japanese convenience store checkout counter",
    goal="Buy at least two items, respond about whether you need a bag/chopsticks, and pay.",
    opening_line_ja="いらっしゃいませ。こちら、温めますか？",
    opening_line_hiragana="いらっしゃいませ。こちら、あたためますか？",
    opening_line_english="Welcome. Shall I heat this up for you?",
    opening_suggestion='Say yes or no to heating, e.g. 「はい、お願いします。」("Yes, please.")',
    guidance="Play the clerk. Ask typical register questions (bag, heating, points card). Mark goal reached once payment is settled.",
)

STATION = Scenario(
    id="station",
    title_en="Asking for Directions at the Station",
    title_ja="駅で道を聞く",
    emoji="🚉",
    description="Ask a station attendant how to get to a destination by train.",
    character="a helpful train station attendant (駅員)",
    setting="the ticket gate area of a busy Japanese train station",
    goal="Find out which line and platform to take to reach a destination, and confirm the fare or transfer.",
    opening_line_ja="はい、どうされましたか？",
    opening_line_hiragana="はい、どうされましたか？",
    opening_line_english="Yes, how can I help you?",
    opening_suggestion='Ask how to get somewhere, e.g. 「新宿までどう行きますか？」("How do I get to Shinjuku?")',
    guidance="Play the attendant. Give directions, line names, and platform numbers. Mark goal reached once the user knows their route.",
)

HOTEL = Scenario(
    id="hotel",
    title_en="Checking in at a Hotel",
    title_ja="ホテルのチェックイン",
    emoji="🏨",
    description="Check in, confirm your reservation, and ask about hotel facilities.",
    character="a courteous front-desk hotel receptionist (フロント係)",
    setting="the front desk of a mid-range hotel in Japan",
    goal="Confirm your reservation under your name and get your room number and breakfast time.",
    opening_line_ja="いらっしゃいませ。ご予約はされていますか？",
    opening_line_hiragana="いらっしゃいませ。ごよやくはされていますか？",
    opening_line_english="Welcome. Do you have a reservation?",
    opening_suggestion='Say you have a reservation and give your name, e.g. 「はい、田中で予約しました。」',
    guidance="Play the receptionist. Confirm reservation details and explain facilities. Mark goal reached once the user has their room info.",
)

DOCTOR = Scenario(
    id="doctor",
    title_en="A Visit to the Doctor",
    title_ja="病院で診察",
    emoji="🏥",
    description="Describe your symptoms to a doctor and understand their advice.",
    character="a calm, reassuring doctor (お医者さん)",
    setting="a small clinic examination room in Japan",
    goal="Explain your symptoms clearly and understand the doctor's diagnosis or advice.",
    opening_line_ja="こんにちは。今日はどうされましたか？",
    opening_line_hiragana="こんにちは。きょうはどうされましたか？",
    opening_line_english="Hello. What brings you in today?",
    opening_suggestion='Describe a symptom, e.g. 「頭が痛いです。」("I have a headache.")',
    guidance="Play the doctor. Ask about symptoms, duration, and give simple advice. Mark goal reached once advice is given and understood.",
)


ALL_SCENARIOS = [RESTAURANT, CONVENIENCE_STORE, STATION, HOTEL, DOCTOR]
_BY_ID = {s.id: s for s in ALL_SCENARIOS}


def list_scenarios() -> list[dict]:
    return [s.to_public() for s in ALL_SCENARIOS]


def get_scenario(scenario_id: str) -> Scenario | None:
    return _BY_ID.get(scenario_id)
