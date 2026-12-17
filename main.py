#!/usr/bin/env python3
"""Print the Self-Incriminating Bug Lines entry and write it to the output dir.

Output location:
    $MAKEFUN_OUTPUT_DIR/entry.txt  (default: /output/entry.txt)
"""

import os
import sys
from pathlib import Path


def load_entry() -> str:
    entry_path = Path(__file__).resolve().parent / "entry.txt"
    if not entry_path.is_file():
        raise SystemExit(f"ERROR: entry file not found: {entry_path}")

    text = entry_path.read_text(encoding="utf-8")
    # Exactly one non-empty line; a single trailing newline is allowed.
    lines = text.splitlines()
    if len(lines) != 1:
        raise SystemExit(
            f"ERROR: entry.txt must contain exactly 1 line, found {len(lines)}"
        )

    entry = lines[0].strip()
    if not entry:
        raise SystemExit("ERROR: entry.txt is empty")
    if not (1 <= len(entry) <= 200):
        raise SystemExit(
            f"ERROR: entry must be 1-200 characters, found {len(entry)}"
        )
    return entry


def main() -> int:
    entry = load_entry()

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_path = output_dir / "entry.txt"
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path.write_text(entry + "\n", encoding="utf-8")

    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
