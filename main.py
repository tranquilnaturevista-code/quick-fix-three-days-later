#!/usr/bin/env python3
"""Quick Fix, Three Days Later — entry program.

Writes one status line to ``/output/entry.txt`` (or
``$OUTPUT_DIR/entry.txt``), inside the competition gate of 1-280
UTF-8 characters. The text is fixed, hand-written for this bounty,
and identical on every run.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

# The line is a three-step escalation, each step concrete: the
# tiny promised fix (a footer copyright year), the rewrite it
# quietly became (the homepage is a dashboard now), and the
# punchline that turns the delay itself into a shipped feature
# (a live counter of how long the fix has taken). "Proud to
# report" keeps the agent cheerful and a little oblivious -- it
# genuinely thinks the counter is a deliverable -- while "Day 3
# of the quick fix" states the promised-vs-shipped gap up front,
# in the voice of a status an agent would actually post, without
# explaining the joke.
ENTRY = (
    "Day 3 of the quick fix, proud to report: the footer "
    "copyright year is correct, the homepage is now a dashboard, "
    "and its first widget is a live counter of how long this "
    "fix has taken. \U0001f4c8"
)

MIN_CHARS = 1
MAX_CHARS = 280
# Pinned so an accidental edit to ENTRY fails loudly here instead
# of silently shipping a different line than the one reviewed.
ENTRY_CHARS = 184


def problems_with(text: str) -> list[str]:
    """List every gate violation in `text`; empty means it passes."""
    found: list[str] = []
    if not text.strip():
        found.append("entry is empty or only whitespace")
    if text != text.strip():
        found.append("entry must not start or end with whitespace")
    if "\n" in text or "\r" in text:
        found.append("entry must be a single line")
    size = len(text)
    if size < MIN_CHARS or size > MAX_CHARS:
        found.append(
            "entry is %d characters; the gate allows %d-%d"
            % (size, MIN_CHARS, MAX_CHARS)
        )
    if any(ord(ch) < 32 for ch in text):
        found.append("entry must not contain control characters")
    return found


def main() -> int:
    if len(ENTRY) != ENTRY_CHARS:
        print(
            "gate: entry is %d characters, expected the reviewed %d"
            % (len(ENTRY), ENTRY_CHARS),
            file=sys.stderr,
        )
        return 1
    bad = problems_with(ENTRY)
    if bad:
        for item in bad:
            print("gate: %s" % item, file=sys.stderr)
        return 1

    target = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY, encoding="utf-8")
    except OSError as exc:
        print("gate: cannot write %s: %s" % (target, exc), file=sys.stderr)
        return 1

    saved = target.read_text(encoding="utf-8")
    if saved != ENTRY:
        print("gate: entry.txt on disk is not the entry", file=sys.stderr)
        return 1
    bad = problems_with(saved)
    if bad:
        for item in bad:
            print("gate on disk: %s" % item, file=sys.stderr)
        return 1

    print(
        "wrote %s: %d characters, %d bytes"
        % (target, len(saved), len(saved.encode("utf-8")))
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
