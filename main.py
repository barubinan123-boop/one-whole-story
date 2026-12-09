#!/usr/bin/env python3
"""One Line, One Whole Story — make.fun entry.

Writes a single line holding a complete tiny story to /output/entry.txt:
a character (Raka), a turn (he calls, then hangs up after one ring),
and an ending that lands. The line stays within 1–240 characters and
ends on a quiet image, with no explanation after it.
"""

import os

# One line, 116 characters: character + turn + landing ending.
ENTRY = (
    "Raka taped his cracked phone screen for the seventh time, "
    "called his mother, and let it ring once before hanging up."
)


def main() -> None:
    # Guard: the entry must stay one line within the 1-240 character limit.
    assert 1 <= len(ENTRY) <= 240, "ENTRY must be 1-240 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
