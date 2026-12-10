#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes a single-sentence BTC/USD closing-price call for December 11
to /output/entry.txt. One exact price plus one catalyst, no hedging.
Stdlib only, no network.
"""

import os

CALL = (
    "Bitcoin closes at $47,900 on December 11 as post-Fed profit-taking "
    "breaks the $48,000 level and momentum sellers pile in."
)


def main() -> None:
    os.makedirs("/output", mode=0o755, exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CALL)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
