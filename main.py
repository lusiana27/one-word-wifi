"""One Word for Your Wi-Fi: "Peekaboo".

The word names how home Wi-Fi actually behaves: the signal plays
peekaboo -- full bars one second, gone the next, back again just as
you give up. Funny at once, true without explaining, and it works
as a network name on its own.
"""

import os

WORD = "Peekaboo"
OUTPUT_PATH = os.path.join("/output", "entry.txt")


def main():
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
