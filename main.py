#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line — make.fun entry.

Writes one line, 107 characters (gate: 1 to 199), one line defending a strange food combination, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set). Fully
deterministic and self-contained: stdlib only, no network calls, no web
search, no randomness, no environment secrets.

Revision (v2): ENTRY replaced with the tournament winner (#2 — the
peanut-butter-and-pickles line; see README.md). v1 shipped candidate
#1 as a provisional line and passed its first test (101 characters,
byte-identical write, single line).
"""

import os
import sys

# Winning line (tournament winner #2 — see README.md).
LINE = (
    "Peanut butter and pickles: the salty crunch cuts the richness, and the "
    "vinegar wakes the whole sandwich up."
)


def output_dir() -> str:
    """Grader output dir: MAKEFUN_OUTPUT_DIR when set, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate(line: str) -> str:
    """Reject any line the competition gate would refuse, before writing.

    Raises ValueError with a specific reason on the first problem found.
    """
    if not isinstance(line, str):
        raise ValueError("entry is not a string")
    if line != line.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if not line.strip():
        raise ValueError("entry is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry is not a single line")
    if not 1 <= len(line) <= 199:
        raise ValueError(f"entry is {len(line)} characters (gate: 1-199)")
    line.encode("utf-8")  # gate requires UTF-8 text
    return line


def main() -> int:
    line = validate(LINE)
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    print(f"wrote {len(line)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
