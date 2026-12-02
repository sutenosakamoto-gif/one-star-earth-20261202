#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth - a one-line entry for the make.fun
bounty u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b.

Writes one line of one-star review of Planet Earth (at most 159
characters) to /output/entry.txt, exactly the same bytes on every run.
"""

import os

LINE = (
    "1 star. 71% water and almost none of it drinkable, one sun with no "
    "dimmer switch, and the checkout line takes 80 years. Would not be "
    "born here again."
)


def write_entry() -> str:
    """Write LINE to the entry file and return the path used."""
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return path


def main() -> None:
    assert 1 <= len(LINE) <= 159, "entry must be 1 to 159 characters"
    write_entry()


if __name__ == "__main__":
    main()
