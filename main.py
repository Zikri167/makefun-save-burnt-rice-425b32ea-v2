#!/usr/bin/env python3
"""Write a short three-step rescue plan for a pot of burnt rice."""

import os
import re

PLAN = (
    "1. Slide the pot off the burner onto a cold damp towel; vent the lid "
    "30 seconds, never stir. 2. Spoon clean top rice into a warm bowl, "
    "leaving every browned grain and the crust behind. 3. Cover with a "
    "damp towel 5 minutes so it drinks the smoke, lift off, and loosen grains."
)


def check(plan):
    """Guard the output contract before anything touches disk.

    The bounty wants one compact block: at most 280 characters and
    exactly three numbered steps, appearing once each and in order.
    Each step also has to carry real words, not just its number.
    """
    if plan != plan.strip() or "\n" in plan:
        raise ValueError("plan must be a single line without outer padding")
    if not 1 <= len(plan) <= 280:
        raise ValueError("plan length must be between 1 and 280 characters")
    found = list(re.finditer(r"(?:^|\s)([0-9]+)\.\s", plan))
    if [int(m.group(1)) for m in found] != [1, 2, 3]:
        raise ValueError("plan must contain steps 1, 2, 3 in order")
    for index, match in enumerate(found):
        end = found[index + 1].start() if index + 1 < len(found) else len(plan)
        if not plan[match.end():end].strip(" ."):
            raise ValueError("every numbered step needs some content")


def main():
    check(PLAN)
    payload = PLAN + "\n"
    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(payload)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8", newline="\n") as handle:
            handle.write(payload)


if __name__ == "__main__":
    main()
