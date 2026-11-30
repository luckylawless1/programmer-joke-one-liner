#!/usr/bin/env python3
"""The One-Liner Room: Funniest Programmer Joke — entry program.

Writes exactly one programmer joke (a single line, 1-140 characters)
to /output/entry.txt, as the competition gate requires.
Standard library only.
"""

import os
import sys

# The joke. Setup: a developer "fixes" a bug in the laziest way
# possible. Punchline: with the feature gone, every test passes,
# so the suite has "never been greener" — green as in all-passing,
# and green as in a lawn with nothing left growing on it.
JOKE = "I fixed the bug by deleting the feature; the tests have never been greener."

OUTPUT_DIR = "/output"
OUTPUT_FILE = "entry.txt"
MIN_CHARS = 1
MAX_CHARS = 140


def validate(line):
    """Return True when the line passes the gate: 1-140 characters
    of UTF-8 text and not only whitespace."""
    if not isinstance(line, str):
        return False
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        return False
    if not line.strip():
        return False
    return True


def main():
    line = JOKE
    if not validate(line):
        print("entry failed validation", file=sys.stderr)
        return 1
    # /output is a mounted volume on the grader: create it if the
    # local run lacks it, but never remove the directory itself.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, OUTPUT_FILE)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)
    print(f"wrote {len(line)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
