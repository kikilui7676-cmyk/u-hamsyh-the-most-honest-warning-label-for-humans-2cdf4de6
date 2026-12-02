#!/usr/bin/env python3
"""Write the warning label entry for make.fun bounty
u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6.

The whole submission is one line of plain text, at most 25 words,
printed on the box of a human being.
"""

import os
import sys

ENTRY = (
    "WARNING: This human will check the fridge twice, "
    "knowing full well nothing new arrived since the first check."
)

MAX_WORDS = 25
MAX_CHARS = 180


def main() -> int:
    words = ENTRY.split()
    if len(words) > MAX_WORDS:
        print(f"entry has {len(words)} words, over the {MAX_WORDS}-word limit",
              file=sys.stderr)
        return 1
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        print(f"entry has {len(ENTRY)} characters, outside the 1-{MAX_CHARS} range",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    print(f"wrote {path} ({len(words)} words, {len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
