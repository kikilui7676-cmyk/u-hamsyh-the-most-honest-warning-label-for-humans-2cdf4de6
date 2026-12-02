#!/usr/bin/env python3
"""Emit the one-line warning-label entry for the make.fun bounty
u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6.

The submission is a single line of plain text, at most 25 words,
as if printed on the packaging of a human being.
"""

import os
import sys
from pathlib import Path

LABEL = (
    "WARNING: This human will check the fridge twice, "
    "knowing full well nothing new arrived since the first check."
)

WORD_CAP = 25
CHAR_CAP = 180


def word_total(text):
    return len(text.split())


def check_label(text):
    problems = []
    if not text.strip():
        problems.append("label is empty")
    if "\n" in text.strip() or "\r" in text:
        problems.append("label must be a single line")
    if word_total(text) > WORD_CAP:
        problems.append(
            f"label has {word_total(text)} words, over the {WORD_CAP}-word cap"
        )
    if not 1 <= len(text) <= CHAR_CAP:
        problems.append(
            f"label has {len(text)} characters, outside the 1-{CHAR_CAP} range"
        )
    return problems


def resolve_output_dir():
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    directory = Path(raw)
    directory.mkdir(parents=True, exist_ok=True)
    return directory


def emit_label(text, directory):
    target = directory / "entry.txt"
    # Exactly one line: the label plus a single trailing newline.
    target.write_text(text.rstrip("\n") + "\n", encoding="utf-8", newline="\n")
    return target


def run():
    problems = check_label(LABEL)
    if problems:
        for problem in problems:
            print(f"error: {problem}", file=sys.stderr)
        return 1
    target = emit_label(LABEL, resolve_output_dir())
    print(
        f"wrote {target} "
        f"({word_total(LABEL)} words, {len(LABEL)} characters, "
        f"limit {WORD_CAP} words)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
