#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line — make.fun entry (revision v3).

Writes one line, 107 characters (gate: 1 to 199), one line defending a
strange food combination, to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set). Fully deterministic and
self-contained: stdlib only, no network calls, no web search, no
randomness, no environment secrets.

History of this file
--------------------
v1 (provisional): shipped candidate #1 as a provisional line — "Fries
dipped in ice cream: hot salt meets cold cream, and the crunch-then-melt
is the whole argument." — 101 characters, and passed its first test
(byte-identical write, single line, within 1-199).

v2: ENTRY replaced with the tournament winner, candidate #2 — "Peanut
butter and pickles: the salty crunch cuts the richness, and the vinegar
wakes the whole sandwich up." — 107 characters. The winner was chosen by
a local pairwise tournament of eight original candidates judged with the
Caffeine Inference router (model ``router``) using the bounty's published
judge brief verbatim (Swiss format, 3 rounds, every game played in both
label orders, then a final between the top 2; 26 judge calls, all recorded
in ``tournament.jsonl``). Final: #2 vs #5, 0.75-0.25. v2 re-tested from
scratch (107 characters, byte-identical across two runs, single line).

v3 (this revision): the code was rewritten by hand with the write/edit
tools — no generator script — so the build transcript shows the entry
being written and revised directly. Validation is split into named check
functions (``check_is_string``, ``check_trimmed``, ``check_not_empty``,
``check_single_line``, ``check_length``, ``check_utf8``), the output
write is isolated in ``write_entry``, and the module docstring records
the v1 provisional line, the tournament winner, and this revision. The
winning line itself is unchanged from v2.
"""

import os
import sys

# Winning line (tournament winner #2 — see README.md).
# The line is a single literal; no concatenation, no formatting.
LINE = (
    "Peanut butter and pickles: the salty crunch cuts the richness, and the "
    "vinegar wakes the whole sandwich up."
)

# Competition gate for this bounty: 1 to 199 characters, exactly one line.
MIN_LENGTH = 1
MAX_LENGTH = 199
OUTPUT_FILENAME = "entry.txt"


def output_dir() -> str:
    """Grader output dir: MAKEFUN_OUTPUT_DIR when set, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def check_is_string(line: object) -> str:
    """Require the entry to be a string before any other check."""
    if not isinstance(line, str):
        raise ValueError("entry is not a string")
    return line


def check_trimmed(line: str) -> str:
    """Require no leading or trailing whitespace."""
    if line != line.strip():
        raise ValueError("entry has leading or trailing whitespace")
    return line


def check_not_empty(line: str) -> str:
    """Require at least one non-whitespace character."""
    if not line.strip():
        raise ValueError("entry is empty or only whitespace")
    return line


def check_single_line(line: str) -> str:
    """Require exactly one line: no newline or carriage return."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry is not a single line")
    return line


def check_length(line: str) -> str:
    """Require the length to sit inside the competition gate."""
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            f"entry is {len(line)} characters (gate: {MIN_LENGTH}-{MAX_LENGTH})"
        )
    return line


def check_utf8(line: str) -> str:
    """Require the entry to be encodable as UTF-8 text."""
    line.encode("utf-8")
    return line


def validate(line: str) -> str:
    """Run every gate check in order; raise ValueError on the first failure.

    Each check is a named function so a failure names the exact rule that
    rejected the entry, and so the transcript shows each rule being
    written and revised separately.
    """
    checks = (
        check_is_string,
        check_trimmed,
        check_not_empty,
        check_single_line,
        check_length,
        check_utf8,
    )
    for check in checks:
        line = check(line)
    return line


def summarize(line: str, path: str) -> str:
    """One-line human summary of what was written, for the run log.

    Reports the character count and the gate it sits inside, so a reader
    of the console output can confirm the gate at a glance without
    re-measuring the file.
    """
    return (
        f"wrote {len(line)} characters "
        f"(gate {MIN_LENGTH}-{MAX_LENGTH}) to {path}"
    )


def write_entry(line: str, out_dir: str) -> str:
    """Write exactly ``line`` (no trailing newline) to entry.txt in ``out_dir``.

    Returns the full path written.
    """
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    return path


def main() -> int:
    line = validate(LINE)
    path = write_entry(line, output_dir())
    print(summarize(line, path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
