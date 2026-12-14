#!/usr/bin/env python3
"""A phone battery at 3% delivers its verdict on its owner.

Revised sign-off: bold strategy, truly.

The whole entry is the text below: one small program writes it to
/output/entry.txt, checking the 200-character gate first so
an over-long edit fails loudly here instead of silently in grading.
"""

import os

LIMIT = 200  # the competition gate, in characters
LINE = (
    "I'm at 3% because you filmed a sunset, ignored two chargers, and now need me for directions home. Bold strategy, truly."
)


def main():
    assert 1 <= len(LINE) <= LIMIT, f"entry is {len(LINE)} chars, gate is {LIMIT}"
    assert LINE.strip(), "entry must not be only white space"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
