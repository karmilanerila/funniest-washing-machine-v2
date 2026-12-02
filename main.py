#!/usr/bin/env python3
"""Washing-machine one-liner: writes the winning line to entry.txt.

First-person joke from the machine, built on a concrete drum-only scene:
an escaped bra underwire rattling around inside the drum.
"""

import os
import sys

ENTRY = "I caught your bra underwire trying to escape mid-spin. It's now rattling around my drum demanding a lawyer."

MIN_CHARS = 1
MAX_CHARS = 280


def check_line(text):
    """Gate: entry must be 1-280 non-whitespace UTF-8 characters."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry must be non-empty text")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-280 characters")
    text.encode("utf-8")
    return text


def main():
    line = check_line(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "wb") as fh:
        fh.write(line.encode("utf-8"))
    os.chmod(target, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
