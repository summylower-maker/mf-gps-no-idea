#!/usr/bin/env python3
"""Deliver the one-line GPS bounty entry to the make.fun output folder.

Reads entry.txt from this script's own directory and copies it to the
location the grader expects.
"""

import os
import sys
from pathlib import Path


def entry_path() -> Path:
    return Path(__file__).resolve().parent / "entry.txt"


def output_path() -> Path:
    dest = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(dest) / "entry.txt"


def main() -> int:
    text = entry_path().read_text(encoding="utf-8")
    if not text.strip():
        print("entry.txt is empty, nothing to deliver", file=sys.stderr)
        return 1
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
