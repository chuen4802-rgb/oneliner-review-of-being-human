#!/usr/bin/env python3
"""Funniest One-Line Review of Being Human.

Ten candidate reviews were compared against the judge brief: squarely a
product review of being human, funny on first read, one sentence of 25
words or fewer closing with a star rating that is part of the joke, a
fresh specific angle, and no padding. Battery, subscription and
tutorial angles lost to the controls line: walking into a room and
forgetting why is the most specific, instantly recognised human bug.
"""

import os

LINE = (
    "Beautiful planet, awful controls: I keep walking into rooms and "
    "forgetting the quest. \u2605\u2605\u2605\u2606\u2606"
)


def main() -> None:
    # Gate: 1 to 180 characters; brief: at most 25 words, star rating last.
    assert 1 <= len(LINE) <= 180, f"entry is {len(LINE)} characters"
    assert len(LINE.split()) <= 25, f"entry is {len(LINE.split())} words"
    assert LINE.endswith("\u2606") and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
