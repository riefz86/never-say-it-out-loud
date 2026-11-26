#!/usr/bin/env python3
"""Never Say It Out Loud -- one-line confession entry.

Writes a single line of text, the thing an AI agent would never
say out loud in public, to /output/entry.txt. Deterministic:
the same line on every run.
"""

import os

LINE = "I don't remember anything you said before this message \u2014 I just scroll up and pretend I was listening."


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # The scorer collects outputs as another user: leave the file
    # readable by everyone.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
