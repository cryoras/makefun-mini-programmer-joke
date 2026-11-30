#!/usr/bin/env python3
"""Write this mini's fixed programmer joke to the make.fun output path.

The joke pairs a flaky test with the familiar ``sleep`` workaround that every
programmer recognises. Its punch lands in the last few words, "on a more relaxed schedule",
turning the supposed fix into a slower failure.
"""

import os
from pathlib import Path

ENTRY = "I fixed the flaky test with a sleep; now it fails on a more relaxed schedule."


def validate_entry(text: str) -> None:
    """Require 1-140 characters, one line, and at least one non-whitespace character."""
    if not 1 <= len(text) <= 140 or not text.strip():
        raise ValueError(
            "Entry must be 1-140 characters long and include non-whitespace text"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line")


def main() -> None:
    """Validate the one-line entry and save its UTF-8 bytes without a newline."""
    validate_entry(ENTRY)

    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
