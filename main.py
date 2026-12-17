#!/usr/bin/env python3
"""A house cat resigns, formally, in one line left on the counter.

Played straight as an employment dispute: the dawn yowling reclassified
as overtime, the litter tray as work outside the contract, and one
closed door as the final insult no professional could accept.
"""

import os

NOTE = (
    "I resign effective immediately: the 6 a.m. yowling was overtime, "
    "the litter tray was never in my contract, and closed doors "
    "were the final insult."
)


def main() -> None:
    assert len(NOTE.split()) <= 25, "resignation runs over 25 words"
    assert len(NOTE) <= 200, "resignation runs over 200 characters"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(NOTE + "\n")
    print(NOTE)


if __name__ == "__main__":
    main()
