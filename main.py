"""Funniest One-Line Programmer Horoscope — make.fun entry.

Writes a single one-line horoscope for a programmer to /output/entry.txt.
The entry is 126 characters, inside the gate of 1-159 characters, and is
written exactly, with no trailing newline. Deterministic, offline,
standard library only: two runs produce byte-identical output.
"""

import os

ENTRY = (
    "Virgo: your code review passes unanimously today \u2014 "
    "because the only reviewer left is the linter "
    "you wrote to approve yourself."
)


def main() -> None:
    text = ENTRY
    if not 1 <= len(text) <= 159:
        raise ValueError("entry must be 1-159 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
