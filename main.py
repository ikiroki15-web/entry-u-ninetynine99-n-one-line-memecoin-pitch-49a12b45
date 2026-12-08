#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry.

Writes a single-sentence pitch for an invented memecoin to /output/entry.txt.
The entry is one line of plain UTF-8 text, 1-160 characters, no trailing newline.
"""

import os

ENTRY = (
    "InboxZero ($ZERO): the only memecoin guaranteed to reach zero, "
    "because in a market full of lies, honesty is the last utility left."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError(f"entry is {len(ENTRY)} characters, must be 1-160")
    if ENTRY != ENTRY.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
