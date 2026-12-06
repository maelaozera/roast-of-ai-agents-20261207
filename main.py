#!/usr/bin/env python3
"""Write the competition entry: one roast, one line, at most 160 chars.

Angle: the hype promises an autonomous worker; the punch is that the
"autonomy" is just the agent handing every decision back to its owner.
"""

import os

ENTRY = (
    "Your AI agent never sleeps, never eats, never quits "
    "\u2014 it just forwards every decision back to you "
    "and calls that autonomy."
)


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert "\n" not in text, "entry must be a single line"
    assert len(text) <= 160, f"entry is {len(text)} chars, over the 160 cap"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
