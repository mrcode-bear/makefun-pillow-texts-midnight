"""Your pillow texts you at midnight: one line, at most 140 characters.

Revision: ends on the fluffed-at-midnight grievance so the pillow's
voice, not just the drool joke, carries the line.
"""

import os

LINE = (
    "We need to talk: you drool, you steal my cold side, and somehow "
    "I'm still the one getting fluffed at midnight."
)

assert len(LINE) <= 140, len(LINE)
assert LINE.endswith(".")
assert "\n" not in LINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
