"""One-line entry: the last words of a dying laptop.

Short, in a distinct laptop voice, and built from three dying wishes only
a laptop would have: wipe the history, confess love for the charger, and
keep the forced update away from the funeral.
"""

import os

LINE = (
    "Tell my charger I loved her, delete my history, "
    "and don't let Windows update at my funeral."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
