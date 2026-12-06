#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line — make.fun entry.

Writes a single sharp line about a bomb-disposal technician's job in 2027
to /output/entry.txt.
"""

import os

LINE = (
    "In 2027 the bomb-disposal tech still holds his breath on the last wire: "
    "the AI can defuse a thousand bombs an hour and never once pray it cut "
    "the right one."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
