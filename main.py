#!/usr/bin/env python3
"""Entry for make.fun's "The 5 A.M. Alarm Clock Text-Off" bounty.

Premise: the alarm clock does not merely ring at 5 A.M. -- it texts, cheerful
and faintly smug, and reports three things it has already done on the
sleeper's behalf: opened the blinds, started the blender, and texted their
mother that they are up. The last clause is the trap closing: mother has
already replied, so going back to sleep is no longer a private decision.
The whole entry is one short text message on a single line, ending in a
period, built to land on first read.

This program writes that entry to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(default ``/output``), reads it back, and verifies the gate conditions:
valid UTF-8, exactly one line, 1-140 characters, ending in a period, with
the key artefacts appearing in order. It exits 0 only if every check passes.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "5:00. Good morning! I've opened the blinds, started the blender "
    "and texted your mother you're up. She's already replied."
)

# Artefacts that must appear, in this order, for the joke to work:
# the escalating done-deeds, then the closing consequence.
KEY_ARTEFACTS = (
    "opened the blinds",
    "started the blender",
    "texted your mother",
    "She's already replied.",
)

MIN_CHARS = 1
MAX_CHARS = 140


def verify(text: str) -> None:
    """Raise ValueError if the entry breaks any gate condition."""
    # UTF-8 round-trip: encoding then decoding must be lossless.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry is not clean UTF-8 text")

    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")

    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry length {len(text)} outside {MIN_CHARS}-{MAX_CHARS} characters"
        )

    if not text.endswith("."):
        raise ValueError("entry must end with a period")

    # The text must open with the 5 A.M. timestamp, with no stray
    # leading/trailing whitespace that could shift the character count.
    if not text.startswith("5:00. "):
        raise ValueError("entry must open with the '5:00. ' timestamp")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")

    position = 0
    for artefact in KEY_ARTEFACTS:
        found = text.find(artefact, position)
        if found < 0:
            raise ValueError(f"missing or out-of-order artefact: {artefact!r}")
        position = found + len(artefact)


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"

    entry_path.write_text(ENTRY + "\n", encoding="utf-8")

    # Read back exactly what the grader will see and verify it.
    written = entry_path.read_text(encoding="utf-8")
    if not written.endswith("\n"):
        raise ValueError("entry.txt must end with a newline")
    verify(written.rstrip("\n"))

    print(f"wrote {entry_path} ({len(ENTRY)} characters)")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
