#!/usr/bin/env python3
"""Write one dating-profile line, as told by the fridge."""

import os

LINE = "He's 31 and single: nine hot sauces, one lemon, 2 a.m. leftover rice — I've kept his secrets cold for years; now he needs someone warm."


def main():
    if not (1 <= len(LINE) <= 200):
        raise ValueError("LINE must be 1-200 characters")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in LINE):
        raise ValueError("LINE must be a single line without control characters")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
