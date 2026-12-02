#!/usr/bin/env python3
"""Standup Alibi Sprint — prints the one-line standup excuse and writes it to the output dir."""
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
# The gate requires 1-180 chars; the file holds exactly the line, no newline.
LINE = (HERE / "entry.txt").read_text(encoding="utf-8").strip()


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
