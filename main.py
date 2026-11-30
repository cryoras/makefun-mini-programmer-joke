#!/usr/bin/env python3
"""Write this mini's fixed programmer joke to the make.fun output path."""

import os
from pathlib import Path

ENTRY = "I fixed the flaky test with a sleep; now it fails on a more relaxed schedule."


def main() -> None:
    """Validate the one-line entry and save its UTF-8 bytes without a newline."""
    if not 1 <= len(ENTRY) <= 140 or not ENTRY.strip():
        raise ValueError("Entry must contain 1–140 non-whitespace characters")

    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
