#!/usr/bin/env python3
"""Solana One-Liner entry writer.

Builds the competition's one-line pitch about Solana and saves it to
/output/entry.txt, exactly one line plus a trailing newline.

The pitch itself is a single sentence: fast, global, and cheap.
"""

import hashlib
import os
import sys

ENTRY_LINE = "Solana moves money anywhere in the world in under a second — for less than a penny."

OUTPUT_PATH = "/output/entry.txt"

MIN_LENGTH = 1
MAX_LENGTH = 200


def check_line(line):
    """Make sure the pitch is a single line within the allowed length."""
    if not isinstance(line, str):
        raise TypeError("entry line must be a string")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must not contain a line break")
    length = len(line)
    if length < MIN_LENGTH or length > MAX_LENGTH:
        raise ValueError(
            "entry line must be %d-%d characters, got %d"
            % (MIN_LENGTH, MAX_LENGTH, length)
        )
    return line


def tidy_line(line):
    """Reject accidental leading/trailing whitespace around the pitch."""
    if line != line.strip():
        raise ValueError("entry line must not have leading/trailing whitespace")
    return line


def render(line):
    """Return the exact bytes that go into the entry file."""
    checked = check_line(tidy_line(line))
    return (checked + "\n").encode("utf-8")


def save_entry(path, payload):
    """Write the entry bytes, creating the output directory if needed."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(payload)
    return path


def main():
    payload = render(ENTRY_LINE)
    saved = save_entry(OUTPUT_PATH, payload)
    digest = hashlib.sha256(payload).hexdigest()
    print("wrote %s (%d bytes, sha256 %s)" % (saved, len(payload), digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
