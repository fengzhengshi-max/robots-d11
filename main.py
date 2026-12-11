#!/usr/bin/env python3
"""Robots moved in: one-line joke.

Writes exactly one single-line joke about robots quietly taking over
everyday life to /output/entry.txt. The output is a fixed string, so
every run produces the same bytes.
"""

import os

JOKE = (
    "My robot vacuum filed an HR complaint about my crumbs, "
    "and HR \u2014 also the vacuum \u2014 ruled in its favour."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(JOKE)


if __name__ == "__main__":
    main()
