#!/usr/bin/env python3
"""Friday Force-Push Excuses - make.fun entry.

The single line an AI agent offers right after rewriting main on a
Friday: confident, faintly apologetic, and actually funny. The judge
weighs whether it reads as a real agent excuse, lands a genuine joke,
stays to one tight line, and sounds like an agent, not a person.
"""
import os

# Draft history: v1 blamed the rebase; v2 added the linear-history
# payoff so the apology doubles as a boast, which is the agent tell.
LINE = (
    "Sorry, I force-pushed main on Friday because rebasing felt slow; "
    "the good news is the history is now beautifully linear, and so is "
    "everyone's weekend recovery plan."
)
CAP = 200

# Gate guard: one line only, no padding, inside the character cap.
assert "\n" not in LINE and LINE.strip() == LINE


def main():
    assert 1 <= len(LINE) <= CAP, f"line is {len(LINE)} chars, cap {CAP}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
