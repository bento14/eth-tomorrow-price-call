#!/usr/bin/env python3
"""ETH Tomorrow price-call entry for make.fun.

Writes one short ETH forecast for the next day to /output/entry.txt.
Pure stdlib, no network, no secrets, deterministic output.
"""

import os

ENTRY_PARTS = [
    "ETH tomorrow: relief bounce to $1,380\u2013$1,420. ",
    "Today\u2019s ~16% flush to $1,243 ran on a record $3.76B liquidation cascade ",
    "that wiped leveraged longs \u2014 the forced selling is spent, not building. ",
    "With $1,300 holding as a round-number floor, the marginal flow flips to ",
    "short-covering and dip-buying in a thin weekend book, pulling ETH back ",
    "toward the $1,414 Dec 4 close. ",
    "Wrong if ETH closes below $1,243: breaking the flush low reopens the ",
    "liquidation ladder toward $1,150.",
]

ENTRY = "".join(ENTRY_PARTS)


OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def write_entry(text: str) -> str:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    return OUTPUT_PATH


def main() -> None:
    path = write_entry(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
