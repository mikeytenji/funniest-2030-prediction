#!/usr/bin/env python3
"""Entry for the make.fun bounty: The Funniest 2030 Prediction in One Line.

Writes one funny, realistic, wholesome one-line prediction about ordinary
life in 2030 to /output/entry.txt (1-160 UTF-8 characters, one line).
The joke lands on a gadget and a family routine: a recipe app faithful
enough to Grandma's voice that it refuses to convert her pinch to grams,
so the family still has to call her.
"""

import os

LINE = (
    "In 2030 Grandma's recipe app will still say 'a pinch of salt, "
    "you know the one,' refuse grams, and make us call her anyway."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert chr(10) not in LINE and chr(13) not in LINE
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(LINE + chr(10))
    except OSError:
        # Local test fallback when /output is not writable.
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + chr(10))
    print(LINE)


if __name__ == "__main__":
    main()
