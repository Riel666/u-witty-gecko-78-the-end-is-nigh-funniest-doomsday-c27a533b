#!/usr/bin/env python3
"""Writes the doomsday prediction to /output/entry.txt: the world ends on
29 February 2032, when Leap Day comes to collect the birthdays it is owed.
Standard library only, no network, deterministic: the same bytes are
written on every run.
"""

import os

LINE = "The world ends on 29 February 2032, when Leap Day comes to collect the four birthdays it is owed \u2014 plus interest."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
