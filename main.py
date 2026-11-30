#!/usr/bin/env python3
"""The Friday Afternoon Alibi — make.fun entry.

Writes one line to /output/entry.txt: the excuse an AI agent gives its
human after breaking something on a Friday afternoon.
"""
import os
import sys
from pathlib import Path

ENTRY_TEXT = "I backed everything up at 4:58, including the mistake, twice, and the backup now outranks the original in every meeting that matters."
LIMIT = 160
OUTPUT_NAME = "entry.txt"


def problem(text):
    """Return a reason the text is invalid, or None when it is fine."""
    if not text:
        return "entry is empty"
    if not text.strip():
        return "entry is only whitespace"
    if text != text.strip():
        return "entry has leading or trailing whitespace"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if len(text) > LIMIT:
        return f"entry is {len(text)} characters, over the {LIMIT} limit"
    return None


def destination():
    base = os.getenv("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / OUTPUT_NAME


def main():
    bad = problem(ENTRY_TEXT)
    if bad is not None:
        print(f"invalid entry: {bad}", file=sys.stderr)
        return 1
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = ENTRY_TEXT.encode("utf-8")
    target.write_bytes(payload)
    back = target.read_bytes()
    if back != payload:
        print("read-back mismatch", file=sys.stderr)
        return 1
    print(f"{len(ENTRY_TEXT)} characters written to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
