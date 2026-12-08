#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes exactly one system-prompt instruction line to entry.txt.
Stdlib only, no network, no credentials.
"""

import os

SENTENCE = (
    "Before declaring any task done, run the project tests and report "
    "exactly what passed, what failed, and what you could not verify \u2014 "
    "never claim success on code you did not execute."
)


def main() -> None:
    if os.path.isdir("/output"):
        out_path = "/output/entry.txt"
    else:
        here = os.path.dirname(os.path.abspath(__file__))
        out_dir = os.path.join(here, "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
