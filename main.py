"""Quantum One-Liner Sprint — make.fun bounty entry.

Writes one line to /output/entry.txt: the excuse a quantum computer
gives for being late — a fresh twist on the measurement problem.
Deterministic, Python 3 standard library only, no network access.

Bounty: Quantum One-Liner Sprint
Slug: u-adzinsyariif-quantum-one-liner-sprint-fbe18676
Gate: /output/entry.txt must be UTF-8 text of 1-280 characters, not only
whitespace, exactly one line.
"""

import os
import sys

ENTRY_TEXT = "Sorry I'm late. I was in a superposition of on my way and still in bed until you observed me."

MIN_CHARS = 1
MAX_CHARS = 280


RAW_CLICHES = (
    "dead and alive",
    "alive and dead",
    "both dead and alive",
    "both alive and dead",
    "mati dan hidup",
    "hidup dan mati",
)


def validate(text):
    """Return a list of problems with ``text``; empty when it is valid.

    Valid means: 1-280 characters, exactly one line, no tabs or control
    characters, no doubled spaces, no leading/trailing whitespace, and
    no raw worn-out Schrodinger cliche without a fresh twist.
    """
    problems = []
    if not isinstance(text, str):
        return ["entry is not text"]
    if len(text) < MIN_CHARS:
        problems.append("entry is empty")
    if len(text) > MAX_CHARS:
        problems.append("entry is longer than 280 characters")
    if text != text.strip():
        problems.append("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        problems.append("entry must be exactly one line")
    if len(text.splitlines()) != 1:
        problems.append("entry must be exactly one line")
    if "\t" in text:
        problems.append("entry contains a tab")
    if any(ord(ch) < 32 for ch in text):
        problems.append("entry contains a control character")
    if "  " in text:
        problems.append("entry contains doubled spaces")
    if text.strip() == "":
        problems.append("entry is only whitespace")
    lowered = text.lower()
    for cliche in RAW_CLICHES:
        if cliche in lowered:
            problems.append("entry uses the raw cliche: " + cliche)
    return problems


def main():
    problems = validate(ENTRY_TEXT)
    if problems:
        for problem in problems:
            print("invalid entry: " + problem, file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_TEXT)
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY_TEXT:
        print("verification failed: entry.txt does not match ENTRY_TEXT",
              file=sys.stderr)
        return 1
    byte_len = len(ENTRY_TEXT.encode("utf-8"))
    print("wrote %s (%d characters, %d bytes)" % (path, len(ENTRY_TEXT),
                                                  byte_len))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
