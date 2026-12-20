#!/usr/bin/env python3
"""A $240 Geography Lesson.

Entry for the make.fun bounty "One Line: The Worst Advice You
Ever Actually Followed" (slug
u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460).

The line is the locked relay text from the team peer review:
Dad's parking rule is the advice, and the tow truck's $240
charge is the cost, told as a geography lesson because the
car had to be collected from wherever the truck took it.
Eighty-seven characters, one line, inside the 140 gate.

Program contract (program/v1): write the line to entry.txt
in the output directory and print it. The output directory
is /output when that directory exists, otherwise a local
output folder beside the working directory, so the same
file runs unchanged in the judge sandbox and on a laptop.
No input is read, no network is touched, and only the
Python standard library is used.
"""

import os

LINE = (
    "Dad said, 'Never pay for parking'; "
    "the tow truck charged me $240 to teach me geography."
)


def output_directory():
    """Return /output in the sandbox, else ./output locally."""
    if os.path.isdir("/output"):
        return "/output"
    return "output"


def write_entry(directory):
    """Create the directory if needed and write entry.txt."""
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    return path


def main():
    # Gate checks: one line, 1 to 140 characters, not blank.
    assert LINE.strip()
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 140
    write_entry(output_directory())
    print(LINE)


if __name__ == "__main__":
    main()
