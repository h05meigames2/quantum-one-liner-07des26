#!/usr/bin/env python3
"""Quantum One-Liner Sprint -- writes one quantum joke line to entry.txt.

Stdlib only, no network access. The joke is fixed: a one-liner about being
late because observation collapsed the superposition.
"""

from __future__ import annotations

import os
import sys

JOKE = "Sorry I'm late. I was in a superposition of on my way and still in bed until you observed me."

MAX_CHARS = 280
MIN_CHARS = 1


def check_line(text: str) -> None:
    """Raise ValueError unless text is a single non-blank line within limits."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if any(ord(ch) < 0x20 for ch in text):
        raise ValueError("entry must not contain control characters")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    text.encode("utf-8")  # raises UnicodeEncodeError on non-encodable text


def output_path() -> str:
    """Resolve the entry.txt path from the environment, with a sane default."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, "entry.txt")


def main() -> int:
    check_line(JOKE)
    target = output_path()
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(JOKE)
    with open(target, "r", encoding="utf-8") as handle:
        roundtrip = handle.read()
    if roundtrip != JOKE:
        raise SystemExit("verification failed: entry.txt does not match the joke")
    print(f"Wrote {len(JOKE)} characters to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
