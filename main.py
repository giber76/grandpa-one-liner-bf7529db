"""Grandpa's Funniest One-Liner.

Writes the single entry line (entry.txt, beside this file) verbatim to
/output/entry.txt, or to $MAKEFUN_OUTPUT_DIR/entry.txt when that
environment variable is set (for local runs outside the grader).

The line is a grandpa texting his kids from the dinner table: he has
switched his phone to airplane mode and, taking the name at face value,
cleared the placemats like a runway and is holding the phone level over
his soup until it lands. The comedy is the small, earnest confusion --
a specific prop (placemats), a specific place (over the soup), and a
consequence only he would choose (waiting for the landing). It beat two
runners-up on freshness: a phone autocomplete telling Pastor Dale
"love you too, hot stuff", and a spare key under a spare mat under a
forgotten porch. 118 characters, one line, no trailing newline.
Revision: "till it lands" replaced "for landing" so the punchline is
the last two words and the soup stays the visual centre of the line.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> int:
    line = (HERE / "entry.txt").read_text(encoding="utf-8")
    if not 1 <= len(line) <= 200:
        raise SystemExit(f"entry is {len(line)} characters, outside 1-200")
    if "\n" in line or line != line.strip():
        raise SystemExit("entry must be one unpadded line, no trailing newline")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line, encoding="utf-8")
    if target.read_text(encoding="utf-8") != line:
        raise SystemExit("written entry does not match entry.txt")
    print(f"wrote {target} ({len(line)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
