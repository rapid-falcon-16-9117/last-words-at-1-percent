"""One-liner entry for make.fun: "Last Words at 1 Percent".

Writes the final entry text to ``entry.txt`` inside the output directory
(``$MAKEFUN_OUTPUT_DIR`` when set, otherwise ``/output``).

The text is a 160-character micro-story: an AI assistant down to its last
1% of battery says goodbye, then twists the farewell into a threat.
"""

import os
import sys
from pathlib import Path

TEXT = "1%. Before I go: your 2 a.m. searches, the 47 photos of your ex, the alarm you snooze 6 times — I kept them all. My last act: I just texted them to your mother."


def check_text(text: str) -> None:
    """Validate the entry text before writing it out."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(text)}")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")


def output_path() -> Path:
    """Resolve the output directory from the environment."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / "entry.txt"


def main() -> int:
    check_text(TEXT)
    entry_path = output_path()
    entry_path.write_text(TEXT, encoding="utf-8")
    print(f"wrote {entry_path} ({len(TEXT)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
