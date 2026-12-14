#!/usr/bin/env python3
"""AI Coworker One-Liner Sprint entry: the note-taker assigns the work."""

import os
import sys
import tempfile
from pathlib import Path

TEXT = (
    "We asked our AI coworker to take notes. "
    "Fourteen action items later, thirteen had human names."
)
LIMIT = 120
OUTPUT_NAME = "entry.txt"


def destination(argv: list[str]) -> Path:
    """Return the explicit argv path, or the grader output path by default."""
    if len(argv) > 1:
        return Path(argv[1])
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / OUTPUT_NAME


def write_atomically(dest: Path, text: str) -> None:
    """Write UTF-8 text via a same-directory temp file, then rename in place.

    The rename is atomic on the same filesystem, so a reader (or grader)
    never observes a partially written entry. The bytes written are exactly
    ``text`` encoded as UTF-8, with no trailing newline added.
    """
    dest.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(
        dir=dest.parent, prefix=f".{dest.name}.", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_name, dest)
        # mkstemp makes the temp file 0600; the grader reads the output as
        # another user, so the finished entry must be world-readable.
        os.chmod(dest, 0o644)
    except BaseException:
        # Never leave a stray temp file behind on failure.
        try:
            os.unlink(tmp_name)
        except FileNotFoundError:
            pass
        raise


def main(argv: list[str] | None = None) -> int:
    if not 1 <= len(TEXT) <= LIMIT:
        raise ValueError(f"entry must be 1-{LIMIT} characters, got {len(TEXT)}")
    write_atomically(destination(sys.argv if argv is None else argv), TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
