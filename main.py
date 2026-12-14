#!/usr/bin/env python3
"""The Funniest One-Line Late Excuse — make.fun bounty entry.

Prints one late excuse and writes the same text to /output/entry.txt.
No dependencies; Python 3 standard library only.
"""

import os
import sys

LINE = (
    "Sorry I'm late \u2014 my GPS said 'recalculating' so many times "
    "I thought it was having a breakdown, so I stayed in the car "
    "to support it emotionally."
)

MIN_CHARS = 1
MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Return the line if it fits the gate, else raise ValueError."""
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    cleaned = line.strip()
    if cleaned != line:
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in cleaned or "\r" in cleaned or "\t" in cleaned:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(cleaned) <= MAX_CHARS:
        raise ValueError(
            f"entry length {len(cleaned)} outside {MIN_CHARS}-{MAX_CHARS}"
        )
    return cleaned


def main() -> int:
    entry = validate(LINE)
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(entry + "\n")
    except OSError:
        # Local runs may not be able to create /output; printing still counts.
        pass
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
