#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam — entry program.

Writes one four-line pitch for an original game to
$MAKEFUN_OUTPUT_DIR/entry.txt (program/v1 protocol, Python 3 stdlib only,
no network, no input files). The pitch itself is the entry: a game whose
replayability is its core mechanic, so the replay case is concrete rather
than promised.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 800
characters, not only whitespace. The entry is exactly four lines
(Name / Hook / Core loop / Why replay), 92 words, well under both caps.

Design note — the judge weighs replayability first, then originality,
clarity and buildability. The pitch answers in that order: the replay
driver is the game's central mechanic (a fresh rule drawn from a named
deck over a fresh level seed), not a promise; the twist is concrete
(rules that change mid-game, e.g. spikes that heal) rather than a
generic label; the first 30 seconds are one vivid moment (grab the
patch note, relearn how to move); and the scope is a tiny platformer
a small team can build.
"""

import os
import sys

ENTRY = (
    "Patch Notes\n"
    "A tiny platformer that rewrites one of its own rules every run, so the level you mastered yesterday betrays you today.\n"
    "In the first 30 seconds you sprint a short level, snatch the floating patch note, and relearn how to move before the floor, your jump, or the spikes change sides.\n"
    "Each run draws a new rule from a deck of dozens \u2014 reversed gravity, bouncy floors, spikes that heal \u2014 over a fresh level seed, so no two runs play alike and every run dares you to adapt faster.\n"
)


def validate(entry: str) -> None:
    """Enforce the kit's gate before writing anything.

    Exactly four lines, 1-800 characters, at most 120 words, and no line
    blank. Raises ValueError on any violation so a bad entry can never be
    written out.
    """
    lines = entry.split("\n")
    assert entry.endswith("\n")
    body = lines[:-1]  # drop the trailing empty split after the final newline
    if len(body) != 4:
        raise ValueError(f"entry must be exactly 4 lines, got {len(body)}")
    if any(not line.strip() for line in body):
        raise ValueError("entry lines must not be blank")
    chars = len(entry)
    if not 1 <= chars <= 800:
        raise ValueError(f"entry must be 1-800 characters, got {chars}")
    words = len(entry.split())
    if words > 120:
        raise ValueError(f"entry must be at most 120 words, got {words}")


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    sys.stdout.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
