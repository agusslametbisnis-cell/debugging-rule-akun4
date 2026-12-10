"""Debugging rule entry: one sentence that saves debugging time.

The program writes one rule to /output/entry.txt. The rule is the entry
for make.fun's "The One-Sentence Debugging Rule" bounty: a single
debugging rule, under 200 characters, that helps developers and AI
coding agents find and fix bugs faster.

The rule itself: reproduce the bug twice before changing a single line
— once to prove it is real, once to prove you understand it. A fix for
a bug you cannot reproduce is just a guess with a commit message.
"""

import sys
from pathlib import Path

MAX_CHARS = 200
OUTPUT_PATH = Path("/output/entry.txt")

ENTRY = (
    "Before you change a single line, reproduce the bug twice: once to "
    "prove it is real, once to prove you understand it — a fix for a bug "
    "you cannot reproduce is just a guess with a commit message."
)


def validate(text: str) -> str:
    """Return the entry text, raising ValueError when it breaks the gate."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry is empty")
    if len(stripped) > MAX_CHARS:
        raise ValueError(f"entry is {len(stripped)} chars, max is {MAX_CHARS}")
    if "\n" in stripped:
        raise ValueError("entry must be one line, no line breaks")
    return stripped


def write_entry(text: str) -> Path:
    """Write the validated entry to /output/entry.txt and report it."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    return OUTPUT_PATH


def main() -> int:
    try:
        text = validate(ENTRY)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    path = write_entry(text)
    print(f"wrote {len(text)} characters to {path}")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
