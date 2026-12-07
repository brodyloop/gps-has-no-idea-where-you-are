#!/usr/bin/env python3
"""GPS joke line entry 2.

Writes exactly one spoken line, in the voice of a GPS unit talking to a
driver who is completely lost, to /output/entry.txt.
"""

import os

# The line is built from its three spoken beats, in the order a GPS would
# say them: the arrival announcement, the (wrong) place, then the device's
# cheerful pride in the shared achievement.
ARRIVAL = "You have arrived at your destination."
PLACE = "It is a cornfield."
PRIDE = "I have never been prouder of us."

LINE = " ".join([ARRIVAL, PLACE, PRIDE])


def main():
    # Gate: exactly one line of UTF-8 text, 1-200 characters.
    assert 1 <= len(LINE) <= 200, "line outside the 1-200 character gate"
    assert "\n" not in LINE, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
