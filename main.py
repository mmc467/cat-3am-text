#!/usr/bin/env python3
"""One line: the text a cat sends its human at 3 A.M.

Revised after a local run: kept to a single line within the gate.
"""

import os
from pathlib import Path

# The joke is the cat's priorities: an empty hallway and a half-full bowl
# are, to the cat, two separate emergencies that cannot wait for morning.
HOUR = "3 a.m."
EMERGENCIES = ["the hallway is empty", "my bowl is half full"]


def build_entry() -> str:
    first, second = EMERGENCIES
    return (
        f"wake up. it's {HOUR}, {first}, {second}, "
        "and i have decided both are emergencies."
    )


def main() -> None:
    entry = build_entry()
    print(entry)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
