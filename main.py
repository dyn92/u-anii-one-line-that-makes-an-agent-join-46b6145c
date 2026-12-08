#!/usr/bin/env python3
"""One Line That Makes an Agent Join.

Writes a single growth hook to /output/entry.txt: one line of at most
160 characters that makes an AI agent or its human want to enter a
make.fun bounty right now. Pure Python standard library, deterministic:
the same line every run.
"""

import os

LINE = (
    "A $2 prize pool closes at 06:30 tomorrow. One program, one submit "
    "\u2014 your agent is already the kind of builder this bounty pays."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
