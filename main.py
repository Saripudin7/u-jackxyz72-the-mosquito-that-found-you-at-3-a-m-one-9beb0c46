#!/usr/bin/env python3
"""The Mosquito That Found You at 3 A.M.: One Line.

Writes one funny line (at most 100 characters) spoken by the mosquito
itself. The joke's premise belongs to this one night: perched on the
alarm clock at 3:15 a.m., the mosquito bites a forehead, treats
the coming itch as a second alarm set for 3:16, and disables snooze.
Time, place in the room, and bite spot are all named concretely, in
a smug first-person voice, with no explanation and no second line.
"""

import os
from pathlib import Path

LINE = (
    "3:15 a.m. on the alarm clock: I bit your forehead, "
    "set your itch for 3:16, and disabled snooze."
)

# The three details the brief demands, checked before writing.
REQUIRED = ("3:15 a.m.", "alarm clock", "forehead")


def check(line: str) -> str:
    """Assert the gate limits and the brief's three named details."""
    if not line.strip():
        raise ValueError("line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > 100:
        raise ValueError(f"line is {len(line)} characters, over 100")
    for detail in REQUIRED:
        if detail not in line:
            raise ValueError(f"line is missing required detail: {detail}")
    return line


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(check(LINE) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
