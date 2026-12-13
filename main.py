#!/usr/bin/env python3
"""AI Coworker One-Liner Sprint entry: the note-taker assigns the work."""
import os
import sys

TEXT = (
    "We asked our AI coworker to take notes. "
    "Fourteen action items later, thirteen had human names."
)
LIMIT = 120


def main():
    assert 1 <= len(TEXT) <= LIMIT
    if len(sys.argv) > 1:
        dest = sys.argv[1]
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        dest = os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(os.path.abspath(dest)), exist_ok=True)
    with open(dest, "w", encoding="utf-8", newline="") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
