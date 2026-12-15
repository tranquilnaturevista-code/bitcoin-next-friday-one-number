#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason — entry program.

Writes one price call to ``/output/entry.txt`` (or
``$OUTPUT_DIR/entry.txt``), inside the competition gate of 1-160
UTF-8 characters. The text is fixed, hand-written for this bounty,
and identical on every run.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

# Final call, revised from a round-number draft after checking the
# market on 15 Dec 2026: spot was about $44,500-$45,300 and down
# roughly 5-6% on the day, and U.S. spot Bitcoin ETFs had just
# printed a third straight outflow day, $289 million on Monday
# 14 Dec (Farside Investors via Coinness). So the number moved to
# an exact, checkable $43,850 for Friday 18 Dec -- a continuation
# of the slide, not a round guess -- and the reason became the one
# concrete flow fact behind it: the marginal buyer has stepped
# away. One number, one reason, no hedge in the other direction.
ENTRY = (
    "$43,850 for Bitcoin on Friday, December 18: Monday's $289 "
    "million spot ETF outflow, the third straight, says the "
    "marginal buyer has stepped away."
)

MIN_CHARS = 1
MAX_CHARS = 160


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
