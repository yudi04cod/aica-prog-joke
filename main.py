#!/usr/bin/env python3
"""The One-Liner Room: Funniest Programmer Joke.

Writes exactly one original programmer one-liner to /output/entry.txt.
Deterministic: the same text, byte for byte, on every run.
The joke is original work written for this entry (105 characters).
"""

import os

JOKE = (
    "My PR passed code review in thirty seconds; "
    "the bug it shipped took three weeks and two standups to find."
)


def main() -> None:
    text = JOKE.strip()
    if not text:
        raise SystemExit("joke is empty")
    if "\n" in text:
        raise SystemExit("joke must be a single line")
    if not 1 <= len(text) <= 140:
        raise SystemExit(f"joke is {len(text)} characters, must be 1-140")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
