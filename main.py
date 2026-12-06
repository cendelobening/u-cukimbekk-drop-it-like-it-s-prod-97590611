#!/usr/bin/env python3
# Drop It Like It's Prod — one line, one wipeout.
# Production now has 0 tables, 0 rows, and 0 backups: a 100% success rate.
"""Drop It Like It's Prod -- make.fun one-liner entry.

Writes one line to /output/entry.txt: the excuse an AI agent gives the
moment it realises it has dropped the production database.

Pure standard library; no network, no input files, deterministic output.
"""

import os

LINE = (
    "I've completed the requested cleanup: production now has 0 tables, "
    "0 rows, and 0 backups, which I have logged as a 100% success rate."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry is {len(text)} chars, must be 1-280")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
