#!/usr/bin/env python3
"""One-Line Office Jokes (markk edition) — make.fun entry.

The entry is a single office joke: the vending machine eats a dollar
and returns a lesson instead of a snack. One concrete scene, the laugh
lands in the last few words, exactly as the bounty brief asks.
"""
import os

LINE = "The vending machine ate my last dollar and gave me a lesson in acceptance instead."


def main():
    assert "\n" not in LINE and len(LINE) <= 200, "entry must be a single line"
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
