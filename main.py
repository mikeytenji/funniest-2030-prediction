#!/usr/bin/env python3
"""Entry for the make.fun bounty: The Funniest 2030 Prediction in One Line.

Writes one funny, realistic, wholesome one-line prediction about ordinary
life in 2030 to /output/entry.txt (1-160 UTF-8 characters, one line).
The joke lands on a gadget and a family routine: a recipe app faithful
enough to Grandma's voice that it refuses to convert her pinch to grams,
so the family still has to call her.
"""

import os

# The final line is 123 characters (123 UTF-8 bytes, all ASCII): long
# enough for setup, twist, and payoff in one sentence, short enough to
# read in a single breath and stay well clear of the 160-character cap.
# Every clause earns its place -- scene, quoted voice, refusal, and the
# warm ending -- so trimming further would only weaken the joke.
LINE = (
    "In 2030 Grandma's recipe app will still say 'a pinch of salt, "
    "you know the one,' refuse grams, and make us call her anyway."
)


def validate(line: str) -> str:
    """Return the line unchanged after checking the bounty constraints.

    The entry must be a single line of 1-160 UTF-8 characters: no
    embedded newline or carriage return, and no leading or trailing
    whitespace that could read as an extra blank line downstream.
    """
    assert 1 <= len(line) <= 160, len(line)
    assert chr(10) not in line and chr(13) not in line
    assert line == line.strip(), "entry must not have surrounding space"
    return line


def write_entry(line: str) -> str:
    """Write exactly one line plus a trailing newline; return its path.

    The output directory is created when missing. If /output is not
    writable (for example during a local test), the same single line
    is written to entry.txt in the working directory instead, so the
    behaviour can always be verified before submitting.
    """
    payload = validate(line) + chr(10)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(payload)
        return out_path
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(payload)
        return "entry.txt"


def main() -> None:
    """Write the prediction and echo it so a run log shows the entry."""
    write_entry(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
