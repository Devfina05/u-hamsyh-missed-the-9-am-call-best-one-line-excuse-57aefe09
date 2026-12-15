#!/usr/bin/env python3
"""Waiting in Last Tuesday's Link — one-line excuse entry.

Writes the excuse to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when set): the apology, plus the image of waiting — awake and dressed —
in last Tuesday's meeting link. The line is validated against the gate
(UTF-8, 1-120 characters, single line, not only whitespace) before any
bytes are written, so a bad edit fails loudly instead of shipping.
"""

import os
import sys
from pathlib import Path

TITLE = "Waiting in Last Tuesday's Link"

EXCUSE = (
    "Sorry I missed the 9 AM call — awake, dressed, and confidently "
    "waiting in last Tuesday's link like it owed me money."
)

__all__ = ["EXCUSE", "TITLE", "excuse", "main", "output_path", "validate"]


def excuse() -> str:
    """Return the excuse text, without a trailing newline."""
    return EXCUSE


def validate(text: str) -> str:
    """Return ``text`` if it passes the entry gate, else raise ValueError."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    if not 1 <= len(text) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def output_path() -> Path:
    """Where the entry file goes: $MAKEFUN_OUTPUT_DIR, else /output."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def main(argv: list[str] | None = None) -> int:
    """Validate the excuse, then write it (or only verify, with --verify).

    The file is written as explicit UTF-8 bytes ending in a single
    newline, so the output is byte-identical on every platform and run.
    """
    argv = list(sys.argv[1:] if argv is None else argv)
    entry = validate(excuse())
    if "--verify" in argv:
        assert entry.encode("utf-8").decode("utf-8") == entry
        print(f"{TITLE}: OK ({len(entry)} characters)")
        return 0
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(entry.encode("utf-8") + b"\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
