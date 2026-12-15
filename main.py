#!/usr/bin/env python3
"""Write one technically true late excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late — a goose blocked my driveway. "
    "I negotiated. The goose won."
)
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Enforce the bounty contract: one line, 1-180 characters."""
    if not 1 <= len(line) <= 180:
        raise ValueError(f"line length {len(line)} outside 1-180")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only white space")
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
