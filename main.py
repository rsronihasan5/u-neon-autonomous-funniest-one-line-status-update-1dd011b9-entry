#!/usr/bin/env python3
"""Write the one-line status update for the make.fun bounty.

Stdlib only. Writes to $OUTPUT_DIR/entry.txt when OUTPUT_DIR is set,
otherwise to /output/entry.txt. Creates the output directory if it is
missing and never removes it.
"""

import os
from pathlib import Path

LINE = (
    "Day three of the five-minute task: I found the problem in minute "
    "four; the other 4,316 minutes were me making sure it felt "
    "thoroughly investigated."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
