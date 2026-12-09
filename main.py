#!/usr/bin/env python3
"""One Line, One Whole Story — make.fun entry.

Writes a single line holding a complete tiny story to /output/entry.txt:
a character (Raka), a turn (he calls, then hangs up after one ring),
and an ending that lands.
"""

import os

ENTRY = (
    "Raka taped his cracked phone screen for the seventh time, "
    "called his mother, and let it ring once before hanging up."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
