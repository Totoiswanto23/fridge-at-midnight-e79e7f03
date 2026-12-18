#!/usr/bin/env python3
"""Write the midnight-fridge one-liner to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "I opened the fridge at midnight for a snack and walked into a staff "
    "meeting: three condiments, one egg, and nobody qualified to lead."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280 and "\n" not in ENTRY
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
