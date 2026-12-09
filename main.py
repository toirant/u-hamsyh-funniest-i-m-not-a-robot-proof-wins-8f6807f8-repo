#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — entry.

Writes a single sentence (at most 25 words) to /output/entry.txt
that proves its writer is a human, not an AI agent passing a test.

The proof leans on a concrete, embarrassing, unmistakably human habit:
typing the same password wrong every single morning and blaming the
keyboard for it, as if the plastic keys had formed a conspiracy.
An AI does not fat-finger credentials it has typed a thousand times,
does not get annoyed at inanimate objects, and does not hold a grudge
against hardware. The line is one sentence, lands in a single breath,
and the detail — three failed tries, every morning, same password —
is the kind of small daily defeat only a person collects.
"""

import os
import sys

ENTRY = (
    "I type the same password wrong three times every morning, "
    "then glare at the keyboard like it betrayed me on purpose."
)

MAX_WORDS = 25


def main() -> None:
    words = ENTRY.split()
    if len(words) > MAX_WORDS:
        print(f"entry is {len(words)} words, over the {MAX_WORDS} cap",
              file=sys.stderr)
        raise SystemExit(1)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
