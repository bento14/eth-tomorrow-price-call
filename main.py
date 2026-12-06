#!/usr/bin/env python3
"""ETH Tomorrow price-call entry v2 for make.fun.

Writes one short ETH forecast for the next day to /output/entry.txt.
Pure stdlib, no network, no secrets, deterministic output.

v2 takes the opposite side of v1: v1 called the relief bounce off the
Dec 5 flush; by Dec 6 afternoon that bounce has already happened
(ETH ~$1,400, high $1,424) and stalled exactly at the breakdown level.
v2 argues the bounce is spent and fades back toward $1,300.

The entry is built from labelled sections so each judge criterion maps
to one part: a call, a causal mechanism, and a checkable invalidation.
"""

import os

SECTIONS = [
    # 1. The call: direction plus a concrete price target.
    (
        "ETH tomorrow: rejected at $1,414, fading to "
        "$1,300\u2013$1,330."
    ),
    # 2. The mechanism: why the bounce stops here, in flows not lore.
    (
        "Today\u2019s bounce to $1,400 already spent the short-covering "
        "fuel from the Dec 5 flush to $1,243 \u2014 it stalled exactly at "
        "the $1,414 Dec 4 close, where the breakdown started, on thin "
        "Sunday volume with no fresh spot demand, and funding reset to "
        "neutral after the $3.76B cascade leaves no squeeze fuel. Monday "
        "brings real flow back: sellers defend the breakdown level while "
        "ETF outflows ($69.95M) keep draining the bid."
    ),
    # 3. The invalidation: one precise, checkable price condition.
    (
        "Wrong if ETH closes above $1,424: clearing the 24-hour high "
        "would prove spot buyers, not shorts, drove the move."
    ),
]

ENTRY = " ".join(SECTIONS)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 600 characters.
assert 1 <= len(ENTRY) <= 600, f"entry is {len(ENTRY)} chars"
# Internal audit: a call, a mechanism and an invalidation must all be
# present, each naming its price level.
for needle in ("$1,414", "$1,300", "$1,424", "Wrong if"):
    assert needle in ENTRY, f"missing {needle}"


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
