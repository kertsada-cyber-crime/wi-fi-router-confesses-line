#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses.

Writes a single deadpan confession line to /output/entry.txt.
Python 3.13, standard library only.
"""

import os

LINE = (
    "After three years of your movie nights, I die at the climax "
    "every night \u2014 it's the only ending I control."
)


def main() -> None:
    # Gate: exactly one line, 1-280 characters, not only whitespace.
    assert 1 <= len(LINE) <= 280, "line must be 1-280 characters"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
