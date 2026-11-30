#!/usr/bin/env python3
"""The Solana One-Liner Open — entry program.

What this program does
----------------------
Writes a single line of copy pitching Solana to ``/output/entry.txt``.
The line is a fixed constant (``LINE`` below): the program never reads
input, never calls the network, and never varies its output — it is
deterministic by design, so the same line is produced on every run.

Why a fixed line
----------------
The competition asks for one line (1–200 characters) that pitches
Solana. The line itself is the entry: it states Solana's core promise
in plain language — money moving anywhere in the world in under a
second, for less than a penny — and the program's only job is to
deliver that exact line, byte for byte, into the file the kit reads.

How it works
------------
1. :func:`validate` checks the line against the competition's gate
   (1–200 characters, single line, no leading/trailing whitespace).
2. :func:`write_entry` writes the validated line plus one trailing
   newline to ``/output/entry.txt`` using UTF-8 and ``\\n`` line
   endings, so the file is identical on any platform.
3. :func:`main` ties the two together and is the script entry point.

Python 3 standard library only; no dependencies, no side effects
beyond the single output file.
"""

LINE = "Solana moves money anywhere in the world in under a second \u2014 for less than a penny."

# Competition gate: the entry must be a single line of 1–200 characters.
MIN_LENGTH = 1
MAX_LENGTH = 200


def validate(line: str) -> str:
    """Check ``line`` against the competition's 1–200 character gate.

    Returns the line unchanged when it passes. Raises :class:`ValueError`
    when the line is empty, longer than 200 characters, spans more than
    one line, or has leading/trailing whitespace — any of which would
    make the entry invalid or change its bytes.
    """
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if len(line) < MIN_LENGTH:
        raise ValueError("entry must be at least 1 character long")
    if len(line) > MAX_LENGTH:
        raise ValueError(f"entry must be at most {MAX_LENGTH} characters long")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    return line


def write_entry(line: str, path: str = "/output/entry.txt") -> None:
    """Write a validated entry line to ``path``.

    Validates the line first via :func:`validate`, then writes it plus
    exactly one trailing newline, UTF-8 encoded with ``\\n`` line
    endings, so the output bytes are identical on every run and every
    platform.
    """
    validated = validate(line)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(validated + "\n")


def main() -> None:
    write_entry(LINE)


if __name__ == "__main__":
    main()
