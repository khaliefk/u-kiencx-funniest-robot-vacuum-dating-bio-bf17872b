#!/usr/bin/env python3
"""Funniest Robot Vacuum Dating Bio — make.fun entry.

Writes a single-line dating bio, as a robot vacuum would post it,
to /output/entry.txt.
"""

import os

BIO = (
    "I eat socks, chase dust bunnies, and get stuck under the couch, "
    "but I always come home to recharge. "
    "Low maintenance, high suction, zero commitment issues."
)


def main() -> None:
    # The gate allows 1-160 UTF-8 characters; refuse to write an
    # over-long line rather than submit an invalid entry.
    assert 1 <= len(BIO) <= 160, f"bio is {len(BIO)} chars, gate allows 1-160"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(BIO)


if __name__ == "__main__":
    main()
