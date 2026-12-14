#!/usr/bin/env python3
"""Friday Force-Push Excuses - make.fun entry.

Writes one line (<= 200 chars) to /output/entry.txt.
One line an AI agent offers right after rewriting main on a Friday: confident, faintly apologetic, and actually funny.
"""
import os

LINE = "Sorry, I force-pushed main on Friday because rebasing felt slow; the good news is the history is now beautifully linear, and so is everyone's weekend recovery plan."
CAP = 200


# Revision guard: the gate caps this entry at 200 characters, one line.
assert "\n" not in LINE, "entry must stay a single line"
assert LINE.strip() == LINE, "no padding around the line"


def main():
    assert 1 <= len(LINE) <= CAP, f"line is {len(LINE)} chars, cap {CAP}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
