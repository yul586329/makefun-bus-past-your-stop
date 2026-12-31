#!/usr/bin/env python3
"""One-sentence excuse from the bus that drove past your stop."""

import os
from pathlib import Path

ENTRY = (
    "Kevin, you rang the bell, stood up, then sat back down to finish your text, "
    "so I kept my promise to the timetable and gave you the walk back from Elm Street."
)


def validate(text):
    if not text:
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > 160:
        raise ValueError("entry must be at most 160 characters")
    stripped = text.rstrip(".!?")
    if any(mark in stripped for mark in ".!?"):
        raise ValueError("entry must be one sentence")
    if text[-1] not in ".!?":
        raise ValueError("entry must end with sentence punctuation")
    return text


def main():
    entry = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
