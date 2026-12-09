#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Writes a single line describing one very particular cat to /output/entry.txt.
The line is a fixed, hand-written string: one cat, named, with a torn ear,
a 4 a.m. fridge ritual, and a laptop habit no other cat could wear.
"""

import os

LINE = (
    "Miso, my one-eyed tabby with a torn left ear, headbutts the fridge "
    "at 4 a.m. for breakfast, then naps on my laptop exactly where "
    "the cursor sits and steals my glasses off my face."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
