#!/usr/bin/env python3
"""Write one unrepentant cat excuse to the make.fun output directory."""

import os
from pathlib import Path

ENTRY = (
    "I nudged it an inch at a time for six minutes, staring straight "
    "at you — at some point, not stopping me became consent."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
