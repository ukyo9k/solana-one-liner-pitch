#!/usr/bin/env python3
"""The Solana One-Liner Open — entry program.

Writes one line of copy pitching Solana to /output/entry.txt.
Python 3 standard library only; deterministic: the same line every run.
"""

LINE = "Solana moves money anywhere in the world in under a second \u2014 for less than a penny."


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
