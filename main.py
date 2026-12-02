#!/usr/bin/env python3
"""Apakah semua air sama? — one-line answer entry.

Writes a single Indonesian one-line answer to /output/entry.txt.
The line answers whether all water is the same, and why:
no — tears are salty, tea is sweet, and PDAM tap water is the
bitterest of all, because it is the wallet that drinks it.
"""

import os

LINE = "Tidak — air mataku asin, air tehku manis, dan air PDAM paling pahit karena diminum oleh dompetku."


def validate(line):
    """Mirror the competition gate: 1-140 chars, one line, not blank."""
    if not line or line.strip() == "":
        raise ValueError("entry is empty or only whitespace")
    if len(line) > 140:
        raise ValueError("entry is longer than 140 characters: %d" % len(line))
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    line.encode("utf-8")
    return True


def verify_written(path, expected):
    """Read the file back and confirm it holds exactly the line."""
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != expected + "\n":
        raise ValueError("written entry does not match the line")
    return True


def main():
    validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    verify_written(path, LINE)


if __name__ == "__main__":
    main()
