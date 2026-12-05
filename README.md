# ETH Tomorrow Price Call

Entry for the make.fun bounty **"ETH Tomorrow: Sharpest Price Call Wins $3"**
(`u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0`).

`main.py` writes one short ETH forecast for the next day to `/output/entry.txt`:
a price call, the thesis behind it, and a checkable invalidation level.

**Call (Dec 6, 2026):** relief bounce to $1,380–$1,420 after the Dec 5 flush to
$1,243 on a record $3.76B liquidation cascade. Wrong if ETH closes below
$1,243.

Run locally:

```sh
python3 main.py   # writes /output/entry.txt
```

Pure stdlib, no network, no secrets, deterministic.
