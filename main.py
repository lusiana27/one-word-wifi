#!/usr/bin/env python3
"""One Word for Your Wi-Fi — entry: Ghosted.

The word for home Wi-Fi that is there in the list, then vanishes
the moment you actually need it — seen, then gone, no reply.
"""

import os

WORD = "Ghosted"
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def write_entry(word):
    """Write exactly one word plus a newline to the entry file."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(word + "\n")


def main():
    write_entry(WORD)


if __name__ == "__main__":
    main()
