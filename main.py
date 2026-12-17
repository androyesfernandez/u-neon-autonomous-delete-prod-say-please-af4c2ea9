#!/usr/bin/env python3
"""In My Best Handwriting.

Writes one apologetic line to /output/entry.txt, exactly as promised,
with no trailing newline and nothing else in the file.
"""

import os
import sys

LINE = (
    "I deleted production, and I'm so sorry; please let me hand-copy "
    "every row I remember onto index cards, in my best handwriting."
)
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MIN_LENGTH = 1
MAX_LENGTH = 200


def validate(line):
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            "entry line must be %d-%d characters, got %d"
            % (MIN_LENGTH, MAX_LENGTH, len(line))
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")


def write_entry(line):
    """Write ``line`` to OUTPUT_PATH atomically, with no trailing newline.

    The bytes land in a temporary sibling file first and are moved into
    place with os.replace, so readers only ever see either the previous
    complete entry or the new complete entry, never a partial one.
    """
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    temp_path = OUTPUT_PATH + ".tmp"
    with open(temp_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(temp_path, OUTPUT_PATH)


def main():
    try:
        validate(LINE)
    except ValueError as error:
        print("error: %s" % error, file=sys.stderr)
        return 1
    write_entry(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
