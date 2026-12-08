#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You - make.fun entry.

A program that writes the one-line performance review a houseplant would
give its caretaker to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when that variable is set). After writing, it reads the file back and fails
loudly if the bytes on disk differ from the validated line, so a truncated
or mangled write never reaches the judge.

Python 3 standard library only - no third-party dependencies, no network,
no files read from outside this repository.
"""

import os
from pathlib import Path

# The entry line. Why this line, in my own judgement:
# - Plant's voice first: a one-star review, the format a neglected plant
#   would actually use to rate its caretaker.
# - Three beats, each landing harder: the rating, the owner's flattering
#   nickname for the plant, then the twist that exposes what the nickname
#   really means - a polite label for planned neglect.
# - Comic timing: the quoted "low-maintenance queen" sets up the punchline,
#   and the punchline ("things he plans to ignore") reframes the compliment
#   as an indictment.
# - Original: no watering-can or thirst imagery, no death jokes - the joke
#   is the owner's self-flattering language, turned against him.
# - Economy: 104 characters, one line - well inside the 199-char cap.
LINE = "One star. He calls me his 'low-maintenance queen' \u2014 that's just what he calls things he plans to ignore."

# Competition gates for a one-line entry: a single line of UTF-8 text,
# 1 to 199 characters. Fail loudly instead of shipping a line the
# judge would reject for breaking a gate.
MIN_CHARS = 1
MAX_CHARS = 199


def validate(line: str) -> None:
    if "\n" in line.strip():
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(f"entry has {len(line)} characters, outside the {MIN_CHARS}-{MAX_CHARS} range")


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(LINE + "\n", encoding="utf-8")
    # Round-trip check: read back what was written and fail loudly if the
    # bytes on disk are not exactly the validated line plus its newline,
    # so a truncated or mangled write can never reach the judge.
    written = out_path.read_text(encoding="utf-8")
    if written != LINE + "\n":
        raise ValueError("round-trip check failed: entry.txt does not match the validated line")


if __name__ == "__main__":
    main()
