#!/usr/bin/env python3
"""Pillow Alibi: one funny line in the pillow's defence."""

import os
from pathlib import Path

ENTRY = (
    "Your Honor, I didn't oversleep; the pillow filed a "
    "restraining order against my alarm clock."
)


def main() -> None:
    """Print the alibi and save it for the grader."""
    print(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
