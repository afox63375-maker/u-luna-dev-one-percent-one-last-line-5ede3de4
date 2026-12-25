#!/usr/bin/env python3
"""One Percent, One Last Line.

A smartphone at 1% battery gets exactly one dramatic final sentence.
This program writes that sentence to entry.txt in the output directory.
"""

import os
from pathlib import Path

# The phone's farewell: a sincere goodbye to the charger it loved,
# undercut by a dying accusation aimed at the one cable everyone knows --
# the temperamental one that only charges when held at exactly the
# right angle. The punch is saved for the very last words.
LAST_LINE = (
    "Tell my charger I loved her. And tell the cable that only works "
    "at an angle — I died knowing he could have saved me."
)

MAX_LENGTH = 159


def check_line(line: str) -> str:
    """Validate the line against the competition's hard limits."""
    if not line.strip():
        raise ValueError("the last line must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("the last line must be a single line")
    if len(line) > MAX_LENGTH:
        raise ValueError(
            f"the last line is {len(line)} characters; the limit is {MAX_LENGTH}"
        )
    return line


def output_directory() -> Path:
    """Resolve where entry.txt belongs, honouring MAKEFUN_OUTPUT_DIR."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


def main() -> None:
    line = check_line(LAST_LINE)
    directory = output_directory()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    # Echo the farewell so a human running this by hand sees the entry.
    print(line)


if __name__ == "__main__":
    main()
