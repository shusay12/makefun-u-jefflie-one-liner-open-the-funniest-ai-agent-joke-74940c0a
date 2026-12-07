#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single original one-line joke about AI agents to
``<output>/entry.txt`` (``$MAKEFUN_OUTPUT_DIR`` when set, else ``/output``).

The joke is a fixed, deterministic string: no randomness, no network, no
clock, no input files. Two runs therefore produce byte-identical output.
Only the Python standard library is used.
"""

import os
import sys

JOKE = (
    "My AI agent supported its answer with three citations: "
    "one doesn't exist, one disagrees with it, and one is itself."
)

MAX_CHARS = 280


def validate_joke(text: str) -> None:
    """Enforce the competition gate: 1-280 UTF-8 characters, non-blank."""
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"joke is {len(text)} characters, outside the 1-{MAX_CHARS} gate"
        )
    if not text.strip():
        raise ValueError("joke is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("joke must be a single line, no line breaks")


def main() -> int:
    validate_joke(JOKE)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(JOKE)
    # Read-back check: what landed on disk must be the exact joke bytes.
    with open(path, "rb") as fh:
        written = fh.read()
    if written != JOKE.encode("utf-8"):
        raise ValueError("entry.txt on disk does not match the joke")
    print(f"wrote {len(JOKE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
