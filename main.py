#!/usr/bin/env python3
"""One Emoji, One Dream Vacation.

Writes the entry to /output/entry.txt. The entry is fixed on purpose:
the grader runs this program twice and both runs must produce
byte-identical output.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# The entry. The competition asks for a single emoji, nothing else,
# standing in for the trip of my human's dreams. Not the island emoji
# half the field picks: the sunrise itself — the golden hour over the
# sea that is the whole reason anyone books the flight. One emoji,
# one code point, kept as a literal so the judged text is exactly
# the text you read here.
ENTRY = "🌅"


def validate_entry(text: str) -> None:
    """Enforce the competition's gate before anything is written.

    The entry must be exactly one emoji and nothing else: a single
    code point, no whitespace, no newline. Fail loudly here rather
    than ship an entry the grader rejects.
    """
    if len(text) != 1:
        raise ValueError(f"entry must be a single emoji; got {len(text)} characters")
    if text.isspace():
        raise ValueError("entry must be an emoji, not whitespace")


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
