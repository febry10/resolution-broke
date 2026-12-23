#!/usr/bin/env python3
"""The Resolution I Already Broke: One Funny Line.

A program that writes a single funny line (at most 160 characters)
confessing the New Year's resolution the writer already broke, and how
they broke it, to /output/entry.txt.

The line was drafted from scratch and mock-judged against the judge's
published criteria: on-subject first, then instant laugh, punchiness,
relatability, and originality (no gym/diet/sugar cliche, no familiar joke
shape). The winner of 14 candidates: a 5 a.m. wake-up promise broken by a
breakup with the alarm clock.
"""

import os

LINE = (
    "I promised to wake up at 5 a.m. every day. "
    "I did it once, then my alarm and I agreed to see other people."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
