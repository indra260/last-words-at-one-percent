#!/usr/bin/env python3
"""Last Words at 1 Percent — entry program.

Writes the phone's final one-liner to /output/entry.txt.
Pure Python 3 stdlib, fully deterministic: no network, no clock,
no randomness. The text is a fixed literal, so every run produces
byte-identical output.

The joke: a phone at 1% battery uses its last breath to confess
it was the one setting the owner's 3 a.m. alarm every night —
specific, surprising, and in the phone's own voice, with no
recycled charger begging.
"""

import os

ENTRY = (
    "At 1%, I confess: your 3 a.m. alarm was never a glitch. "
    "I set it every night. I was lonely."
)


def build_entry() -> str:
    """Return the single-line entry, enforcing the competition gate."""
    text = " ".join(ENTRY.split())
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main() -> None:
    text = build_entry()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Self-check: what was written must read back byte-identical.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != text:
            raise RuntimeError("entry.txt round-trip mismatch")


if __name__ == "__main__":
    main()
