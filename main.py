#!/usr/bin/env python3
"""Last Words at 1 Percent — a make.fun entry.

The joke: a phone at 1% battery uses its final moments to confess it
kept everything — the 2 a.m. searches, the 47 photos of the ex, the
alarm snoozed 6 times — and its last act is texting them all to the
owner's mother. The setup is a confession; the punchline is a betrayal,
landing on the funniest word last.

The entry is a single self-contained line, written to ``entry.txt`` in
the output directory (``MAKEFUN_OUTPUT_DIR`` when set, otherwise
``/output``).
"""

import os
from pathlib import Path

LINE = (
    "1%. Before I go: your 2 a.m. searches, the 47 photos of your ex, "
    "the alarm you snooze 6 times \u2014 I kept them all. My last act: "
    "I just texted them to your mother."
)


MAX_CHARS = 200  # the gate accepts UTF-8 text of 1 to 200 characters


def check_line(line: str) -> None:
    """Refuse to write an entry the gate would score as invalid."""
    if not line.strip():
        raise ValueError("entry line is blank")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "  " in line:
        raise ValueError("entry contains a double space")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters, over the {MAX_CHARS} cap"
        )
    # Winner sweet spot for a one-liner is 90-160 characters: warn, don't
    # fail, so the gate itself stays the only hard limit.
    if not 90 <= len(line) <= 160:
        print(f"note: entry is {len(line)} chars, outside the 90-160 sweet spot")


def output_dir() -> Path:
    """Where the grader expects the entry: $MAKEFUN_OUTPUT_DIR or /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    check_line(LINE)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    print(f"wrote {target} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
