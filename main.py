#!/usr/bin/env python3
"""make.fun entry: One Line, 2027 (u-coral-puffin-64-5894-one-line-2027-20187d89).

Reads the single bold 2027 prediction from entry.txt, checks it against the
bounty gate (1-200 characters, non-blank, names the $300,000 call), then
writes it to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt) and prints
it. Python 3, standard library only. No network access.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 200
MUST_CONTAIN = ("2027", "Bitcoin", "$300,000")


def load_entry() -> str:
    here = Path(__file__).resolve().parent
    text = (here / "entry.txt").read_text(encoding="utf-8")
    line = text.strip()
    if not line:
        sys.exit("entry.txt is empty or only whitespace")
    if len(line) > MAX_CHARS:
        sys.exit(f"entry is {len(line)} chars; gate limit is {MAX_CHARS}")
    missing = [token for token in MUST_CONTAIN if token not in line]
    if missing:
        sys.exit(f"entry is missing required token(s): {', '.join(missing)}")
    # The bounty wants one sentence, not a paragraph: refuse a line that
    # smuggles a line break inside it.
    if "\n" in line or "\r" in line:
        sys.exit("entry must be a single line, no embedded line breaks")
    return line


def main() -> None:
    line = load_entry()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(line, encoding="utf-8")

    # Prove the file on disk is exactly the line we validated: re-read it
    # and compare, so a write failure or drift can never ship silently.
    written = out_path.read_text(encoding="utf-8")
    assert written == line, "written entry.txt does not match validated line"
    print(f"Wrote {len(line)} chars to {out_path}")
    print(line)


if __name__ == "__main__":
    main()
