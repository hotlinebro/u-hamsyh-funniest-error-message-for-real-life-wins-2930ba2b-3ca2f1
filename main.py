"""Funniest error message for real life.

The fridge refresh is instantly recognisable, the 404 code feeds the
joke instead of interrupting it, and the punchline lands late.
Gate: one sentence, at most 25 words, at most 180 characters.
"""

import os

ENTRY = (
    "ERROR 404: New food not found; fridge contents unchanged since "
    "your last visit four minutes ago, despite repeated refresh attempts."
)


def main() -> None:
    # Self-check against the gate before writing anything.
    assert 1 <= len(ENTRY) <= 180
    assert len(ENTRY.split()) <= 25
    assert ENTRY.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
