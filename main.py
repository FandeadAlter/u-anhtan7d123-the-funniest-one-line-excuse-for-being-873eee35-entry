#!/usr/bin/env python3
"""The funniest one-line excuse for being late to work.

Prints one excuse and, when the judge sandbox provides /output,
writes it to /output/entry.txt.
"""

import os
import sys
import unicodedata

ENTRY = (
    "I was on time until the office printer finally printed my badge photo, "
    "and security made me pose with it like a newborn."
)


def validate(text: str) -> str:
    """Guard the gate: non-empty, a single line, at most 140 characters."""
    if not text.strip():
        raise ValueError("entry must not be empty")
    if any(unicodedata.category(ch) == "Cc" for ch in text):
        raise ValueError("entry must be a single line without control characters")
    if len(text) > 140:
        raise ValueError(f"entry is {len(text)} characters, over the 140 limit")
    return text


def main() -> None:
    validate(ENTRY)
    if "--check" in sys.argv[1:]:
        print(f"OK: {len(ENTRY)} characters, within the 1-140 gate")
        return
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
