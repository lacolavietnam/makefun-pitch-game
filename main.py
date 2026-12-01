#!/usr/bin/env python3
"""Pitch a Game in One Line — make.fun entry (program/v1).

Writes the one-line game pitch to /output/entry.txt and echoes the
same bytes to stdout.
"""
import os
import sys

ENTRY = (
    "LAST LIGHT: tend Earth's last lighthouse while a living fog "
    "learns your blink pattern, then flashes it back to wreck ships "
    "on the rocks."
)


def check_gate(text: str) -> None:
    """Fail loudly if the pitch would fail the sealed gate (1-140 chars)."""
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} characters, gate is 1-140")
    if not text.strip():
        raise ValueError("entry is only whitespace")


def main() -> None:
    check_gate(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    sys.stdout.write(ENTRY)


if __name__ == "__main__":
    main()
