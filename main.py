#!/usr/bin/env python3
"""The Cat's One-Line Resignation Letter.

Writes a single formal resignation line (at most 25 words, at most
200 characters) to /output/entry.txt, as the competition gate requires.

Three candidate letters were drafted against the judge brief:
  1. The ignored 6 a.m. briefing and yesterday's tuna, closing with
     a severance claim on the good chair.
  2. The unscooped litter box, the repeated 'chicken' flavour, and a
     closed-door policy violated by vacuuming.
  3. Hired to be adored, not filmed mid-yawn, dressed for holidays,
     and introduced to guests as "the shy one".

Candidate 1 is the one filed. It treats the two frictions every cat
owner recognises (the dawn wake-up call and the rejected meal) as
terms of employment, keeps a straight formal register, and lands its
sting on the last word: a cat that has occupied the human's chair
for years now claims it outright as severance, which is both the
joke and the threat the owner glances nervously at their own cat for.
An earlier draft ended on compulsory lap attendance "as if this were
a family"; the chair is sharper, more visual, and less sentimental.
"""

import os
import sys

# The three drafted candidates, kept here so the choice stays auditable.
CANDIDATES = (
    "Dear Management, I resign effective immediately; my 6 a.m. "
    "briefing was ignored, dinner was yesterday's tuna, and I am "
    "taking the good chair as severance.",
    "Effective immediately, I resign: the litter box remains "
    "unscooped, dinner was the 'chicken' flavour again, and my "
    "closed-door policy was violated by vacuuming.",
    "Please accept my resignation: I was hired to be adored, not "
    "filmed mid-yawn, dressed for holidays, and introduced to guests "
    "as 'the shy one.'",
)

# Index of the letter actually filed with Management.
CHOSEN = 0

MAX_WORDS = 25
MAX_CHARS = 200


def validate(line: str) -> str:
    """Hold the chosen letter to the gate: one line, short, non-empty."""
    if not line.strip():
        raise ValueError("resignation letter is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("resignation letter must be a single line")
    if len(line.split()) > MAX_WORDS:
        raise ValueError("resignation letter exceeds 25 words")
    if len(line) > MAX_CHARS:
        raise ValueError("resignation letter exceeds 200 characters")
    return line


def output_path() -> str:
    """Where the letter is filed; /output/entry.txt in the grader.

    ENTRY_OUTPUT only exists so the same program can be smoke-tested
    locally without touching the grader's /output directory.
    """
    return os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> int:
    letter = validate(CANDIDATES[CHOSEN])
    path = output_path()
    parent = os.path.dirname(path)
    if parent and not os.path.isdir(parent):
        os.makedirs(parent, exist_ok=True)
    # No trailing newline: the note on the counter is exactly one line,
    # and a smaller file wins an exact tie.
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(letter)
    return 0


if __name__ == "__main__":
    sys.exit(main())
