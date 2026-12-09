#!/usr/bin/env python3
"""Writes one out-of-office line to /output/entry.txt."""

import os

ENTRY = "I'm teaching my dad to text \u2014 if he replies in all caps, blame my sister, she gave him the phone."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
