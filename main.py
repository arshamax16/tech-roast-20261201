#!/usr/bin/env python3
"""One-Line Tech Roast entry: write the roast to /output/entry.txt."""

import os
import sys

LINE = "My AI assistant apologized for hallucinating, then hallucinated the apology."


def main() -> int:
    if not 1 <= len(LINE) <= 160:
        print(f"line is {len(LINE)} chars, must be 1-160", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("line is blank", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    with open("/output/entry.txt", "r", encoding="utf-8") as fh:
        if fh.read() != LINE:
            print("entry.txt round-trip mismatch", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
