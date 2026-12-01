#!/usr/bin/env python3
"""Last Words at 1 Percent — make.fun bounty entry.

Writes the phone's last words at 1% battery to /output/entry.txt.
Stdlib only, deterministic, no network, no input.
"""

import os
import sys

ENTRY = (
    "At 1%, my final confession: I never backed up your photos, "
    "and honestly, some of them deserved to die with me."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = ENTRY.strip()
    # One line only: no embedded newline, so the judge reads a single farewell.
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 200:
        print(f"entry must be 1-200 chars, got {len(text)}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
