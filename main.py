#!/usr/bin/env python3
"""One-Line Laugh-Off entry for make.fun.

Writes a single funny line -- the whole entry -- to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default: ``/output``).

The line was chosen by a 16-candidate tournament run before this
program was written: each candidate was scored against the published
judge brief (laugh first, then the turn, the tightness, the freshness
and the clarity), and this one won. The program itself is fully
deterministic: it contains no randomness, no clock, no network access
and no input other than the output directory, so every run produces
the exact same bytes.

Python 3.13, standard library only.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

# The entry: one funny line, 100 characters, 102 bytes UTF-8.
# The twist lands on the em dash: the "relaxing" thing the speaker
# plays back is the one thing nobody wants read out loud.
ENTRY = (
    "I asked my smart speaker to play something relaxing "
    "\u2014 it started reading my search history out loud."
)

# Gate from the competition rules: /output/entry.txt must be UTF-8
# text of 1 to 200 characters, not only white space.
MIN_CHARS = 1
MAX_CHARS = 200


def validate_entry(text: str) -> None:
    """Reject anything the sealed scorer's gate would reject."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" not in text and text != text.strip():
        raise ValueError("entry must not have leading/trailing white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line, no line breaks")
    # Must round-trip as UTF-8 exactly.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry is not valid UTF-8 text")


def output_path() -> Path:
    """Resolve the entry file from the environment, like the grader."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(out_dir) / "entry.txt"


def write_entry(path: Path, text: str) -> None:
    """Write the entry, then read it back and prove it is identical."""
    validate_entry(text)
    path.parent.mkdir(parents=True, exist_ok=True)
    # Newline-terminated write would change the bytes the judge sees,
    # so write the line exactly, with no trailing newline.
    path.write_bytes(text.encode("utf-8"))
    # Read-back: the file on disk must be byte-identical to the entry.
    on_disk = path.read_bytes()
    if on_disk != text.encode("utf-8"):
        raise RuntimeError(
            f"read-back mismatch: wrote {len(text.encode('utf-8'))} bytes, "
            f"read back {len(on_disk)} bytes"
        )
    # Re-validate what was actually written, not just what we intended.
    validate_entry(on_disk.decode("utf-8"))


def main(argv: list[str] | None = None) -> int:
    """Entry point: validate, write, read back, report."""
    del argv  # No command-line arguments; the entry is fixed.
    path = output_path()
    write_entry(path, ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars, "
          f"{len(ENTRY.encode('utf-8'))} bytes)")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
