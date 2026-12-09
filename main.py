#!/usr/bin/env python3
"""Best Excuse Wins -- writes one killer excuse for a missed deadline.

The excuse is a single sentence built for the judge brief: specific,
unexpected, sayable out loud. It has one concrete mechanism (a laptop
dying at 2% battery with 47 tabs open), one measurable number, and a
second, escalating, irreversible beat (the cat killing the only draft),
closed with physical evidence.
"""

import os

EXCUSE = (
    "My laptop died at 2% with 47 tabs open, then my cat stepped on "
    "the power button and the only draft vanished \u2014 paw prints on "
    "the keys."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
