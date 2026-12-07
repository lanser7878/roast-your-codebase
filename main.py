#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase - make.fun bounty entry.

Running this program writes one codebase-roast line to
/output/entry.txt (and prints it). The gate scorer checks the file is
UTF-8 text of 1 to 180 characters, then the house judge compares the
roasts in pairs and ranks them by win rate.
"""

import os

LINE = (
    "Our codebase still runs a 'temporary' auth bypass from 2019, so "
    "the login page is a suggestion with a password field."
)


def output_dir() -> str:
    """The competition's output directory; fall back to ./output locally."""
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return "output"


def main() -> None:
    if not 1 <= len(LINE) <= 180 or "\n" in LINE:
        raise ValueError("entry line must be one line of 1-180 characters")
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
