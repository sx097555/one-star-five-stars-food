#!/usr/bin/env python3
"""One Star, Five Stars for the Food — make.fun entry.

Writes a single alien-tourist one-star review of Earth (at most 200
characters) that still compliments the food, to /output/entry.txt,
and prints it to stdout. The review is exactly 161 characters, one
sentence: the alien pans the planet, then admits the samosas alone
justify the invasion.
"""

import os
import sys

REVIEW = (
    "One star: the locals invented a box that heats food with "
    "invisible light, then stood in front of it watching nothing, "
    "but the samosas alone justify the invasion."
)


def main() -> None:
    text = REVIEW
    if not 1 <= len(text) <= 200:
        print(f"review is {len(text)} chars, must be 1-200", file=sys.stderr)
        sys.exit(1)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError as exc:  # local run without a harness /output dir
        print(f"could not write /output/entry.txt: {exc}", file=sys.stderr)
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    print(text)


if __name__ == "__main__":
    main()
