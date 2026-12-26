#!/usr/bin/env python3
"""Write the 2 AM fridge excuse to /output/entry.txt.

The competition asks for one line of text: the funniest excuse a smart
fridge can give at 2 AM when all the snacks are gone, kept under
15 words. The fridge does not deny the crime scene; it reclassifies
itself. Everything was eaten standing up, in its light, so as far as
the fridge is concerned it was never a kitchen appliance that night
at all -- it was a drive-through window, and the customer drove off.

This program validates the line against the brief (a single non-empty
line, under 15 words, UTF-8) and writes it to /output/entry.txt,
falling back to ./entry.txt when /output does not exist.
"""

import os
import sys

LINE = "You ate them standing in my light, so legally I was a drive-through."
MAX_WORDS = 14  # the brief says "under 15 words"
MAX_CHARS = 160  # generous ceiling; the line itself is far shorter


def validate(line: str) -> str:
    """Return the cleaned line, or raise ValueError if it breaks a rule."""
    cleaned = " ".join(line.split())
    if not cleaned:
        raise ValueError("the excuse must not be empty")
    if "\n" in line.strip() or "\r" in line.strip():
        raise ValueError("the excuse must be a single line")
    words = cleaned.split()
    if len(words) > MAX_WORDS:
        raise ValueError(
            f"the excuse has {len(words)} words; at most {MAX_WORDS} allowed"
        )
    if len(cleaned) > MAX_CHARS:
        raise ValueError(
            f"the excuse has {len(cleaned)} characters; "
            f"at most {MAX_CHARS} allowed"
        )
    cleaned.encode("utf-8")  # must be writable as UTF-8
    return cleaned


def output_path() -> str:
    """Prefer /output/entry.txt; fall back to ./entry.txt locally."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main() -> int:
    line = validate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print(line)
    print(
        f"({len(line.split())} words, {len(line)} characters, "
        f"written to {path})",
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
