#!/usr/bin/env python3
"""One Emoji for the Market Today.

Writes exactly one emoji to /output/entry.txt: the funniest, sharpest
single-glyph read on the market of Friday 5 December 2026.

The market that day: a meltdown. US stocks closed sharply lower as an
AI sell-off deepened (S&P 500 -1.47%, Nasdaq -2.37%, Nvidia about -8%
after OpenAI revenue worries), and Bitcoin flash-crashed roughly -15%
to about $42k, its lowest since early 2024, with ~$3.7B of liquidations
and the Fear & Greed gauge at 9 (extreme fear). Stocks melted, crypto
melted, portfolios melted.

The pick, MELTING FACE (U+1FAE0), is the joke that lands on that exact
day: the market is not just down, it is melting away in front of you.
It is funnier than a plain chart emoji, sharper than a generic sad face
(it names the meltdown, not just the mood), legible at a glance, and it
could only be the pick for a meltdown day -- on a calm green day it
would make no sense at all. It is also not the modal pick: the obvious
chart-down emoji is what every entry reaches for first, and identical
entries share one rate with the earlier receipt ahead.

Deterministic by design: no clock, no randomness, no network, no
input. The scores below are fixed constants; the winner is the
argmax with first-in-list tie-break, so every run writes the same
single byte sequence.
"""

from pathlib import Path

# Candidate emoji, scored 0-5 on the judge's criteria, in order:
#   funny  -- biggest laugh as a take on what the market is doing
#   sharp  -- lands on something true about today's market
#   legible -- the joke reads at a glance, no caption needed
#   today  -- could only be the pick for this market, on this day
# Scores are fixed constants chosen for the 5 Dec 2026 meltdown.
CANDIDATES = [
    # (emoji, name, funny, sharp, legible, today)
    # Note: some candidates are multi-code-point sequences (e.g. the
    # spiral-eyes face joins two code points with ZWJ); the winner is
    # checked below to be exactly one code point.
    ("🫠", "melting face",        5, 5, 5, 5),
    ("🎢", "roller coaster",      4, 4, 5, 3),
    ("💸", "money with wings",    4, 4, 4, 3),
    ("📉", "chart decreasing",    2, 4, 5, 2),
    ("🪦", "headstone",           4, 3, 4, 3),
    ("😵‍💫", "face with spiral eyes", 3, 3, 3, 2),
    ("🤡", "clown face",          3, 2, 4, 2),
    ("🆘", "SOS button",          2, 2, 3, 2),
]

OUTPUT_PATH = Path("/output/entry.txt")


def select_emoji() -> str:
    """Pick the highest-scoring emoji; ties go to the earliest listed."""
    best = None
    best_score = -1
    for emoji, _name, funny, sharp, legible, today in CANDIDATES:
        # The judge weighs funniness first, then sharpness, so those two
        # count double; legibility and being picked-for-today count once.
        score = 2 * funny + 2 * sharp + legible + today
        if score > best_score:
            best = emoji
            best_score = score
    if best is None or len(best) != 1:
        raise ValueError("winner must be exactly one code point")
    return best


def validate(entry: str) -> None:
    """The gate: exactly one emoji, nothing else -- no words, no spaces,
    no newline. A single code point keeps this unambiguous."""
    if len(entry) != 1:
        raise ValueError(f"expected exactly 1 character, got {len(entry)}")
    if entry.isspace():
        raise ValueError("entry must not be only whitespace")
    if not entry.isprintable():
        raise ValueError("entry must be printable")


def main() -> None:
    emoji = select_emoji()
    validate(emoji)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file holds exactly one emoji and nothing else.
    OUTPUT_PATH.write_text(emoji, encoding="utf-8")


if __name__ == "__main__":
    main()
