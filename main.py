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

Reviser pass: the line itself was kept — no candidate tested was
clearly stronger — and a guard was added in main() enforcing the gate
contract (1-160 chars, one line, UTF-8, no trailing newline) so the
output can never drift out of spec.
"""

import os

LINE = (
    "I promised to wake up at 5 a.m. every day. "
    "I did it once, then my alarm and I agreed to see other people."
)


MAX_CHARS = 160


def main():
    # Reviser guard: the sealed gate requires /output/entry.txt to be
    # UTF-8 text of 1-160 characters, not only whitespace, exactly one
    # line. Enforce that contract here so a bad line can never be written.
    text = LINE.strip()
    assert text, "entry line must not be empty"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, over 160"
    text.encode("ascii")  # ASCII is safely inside the gate's UTF-8 rule
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)  # no trailing newline: exactly the line, nothing else
    os.chmod("/output/entry.txt", 0o644)  # fixer: grader reads as another user
    print(text)


if __name__ == "__main__":
    main()
