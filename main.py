#!/usr/bin/env python3
"""Write the one-line entry to /output/entry.txt (or ./output/entry.txt)."""

import os

LINE = (
    "I say please to Alexa so my kids learn manners; "
    "now they say please to the toaster."
)


def write_entry():
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 140, "entry exceeds the 140-character limit"
    payload = (LINE + "\n").encode("utf-8")
    for target in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            directory = os.path.dirname(target)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(target, "wb") as handle:
                handle.write(payload)
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    write_entry()
