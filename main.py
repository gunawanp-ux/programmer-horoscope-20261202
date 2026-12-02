#!/usr/bin/env python3
"""Entry for make.fun bounty: Funniest One-Line Programmer Horoscope.

Writes one original one-line programmer horoscope to /output/entry.txt.
"""

import os

ENTRY = (
    "Scorpio: Mercury enters your code review this week — every comment you left "
    "as a joke returns as a ticket assigned to you, due Friday."
)
MAX_CHARS = 159


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry length {len(ENTRY)} out of range"
    assert "\n" not in ENTRY.strip(), "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
