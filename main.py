"""The GPS Has No Idea Where You Are — make.fun entry.

Writes exactly one joke line, spoken in the voice of a GPS unit to a
driver who is completely lost, to /output/entry.txt.

Gate (kit RULES.txt): /output/entry.txt must be UTF-8 text of 1 to
200 characters, not only white space.
"""

import os

LINE = "I have found a shorter route. It goes through a lake. I remain optimistic."


def main():
    # Enforce the kit gate before writing: 1-200 chars, one line, UTF-8.
    if not (1 <= len(LINE) <= 200):
        raise SystemExit(f"line is {len(LINE)} chars, outside the 1-200 gate")
    if "\n" in LINE or not LINE.strip():
        raise SystemExit("line must be a single non-blank line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
