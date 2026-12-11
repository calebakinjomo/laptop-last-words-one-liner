#!/usr/bin/env python3
"""Write one dying laptop's last words to /output/entry.txt.

Entry for make.fun's "The Funniest One-Line Thing Your Laptop Said
Before Dying" bounty. Deterministic: the same line, byte for byte,
on every run. The OUTPUT_PATH environment variable may override the
destination for local simulation; the default is exactly
/output/entry.txt.
"""

import os
from pathlib import Path

LINE = "1% left, screen flickering: you were never on mute. I simply chose mercy."


def main() -> None:
    if not 1 <= len(LINE) <= 120:
        raise ValueError("entry line must be 1-120 characters")
    destination = Path(os.environ.get("OUTPUT_PATH") or "/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
