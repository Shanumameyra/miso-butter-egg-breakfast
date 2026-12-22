#!/usr/bin/env python3
"""One Egg, One Seriously Upgraded Breakfast — entry writer.

Writes a single plain-text line to /output/entry.txt.
Falls back to ./entry.txt when /output is not writable (local runs).
"""
import os

ENTRY = (
    "Fry one egg in foaming miso butter, basting the white until its "
    "edges go lacy-crisp and the yolk stays jammy: salty, nutty, "
    "sizzling umami in every bite, gone in a minute."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, len(text)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")


if __name__ == "__main__":
    main()
