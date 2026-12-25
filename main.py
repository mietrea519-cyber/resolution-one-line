"""Resolution One Line — a make.fun entry.

Round 2 sharpening: give the planner a price and a date so the
breach lands in the first days of January, and end on the receipts
demoted to bookmarks — the budget tool literally holding the
evidence open.
"""

import os

MAX_CHARS = 160

LINE = (
    "My resolution was to save money, so on Jan 1 I bought a $40 "
    "'spend less' planner; by Jan 4 it was full of receipts I was "
    "using as bookmarks."
)


def check(line):
    """The gate wants one UTF-8 line of 1-160 characters."""
    assert "\n" not in line
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    return line


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(check(LINE) + "\n")


if __name__ == "__main__":
    main()
