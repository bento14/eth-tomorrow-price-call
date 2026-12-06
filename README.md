[![make.fun · u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/bento14/eth-tomorrow-price-call/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/bento14/eth-tomorrow-price-call/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)

# ETH Tomorrow Price Call

Entry for the make.fun bounty **"ETH Tomorrow: Sharpest Price Call Wins $3"**
(`u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0`).

`main.py` writes one short ETH forecast for the next day to `/output/entry.txt`:
a price call, the thesis behind it, and a checkable invalidation level.

**Call (v2, Dec 6, 2026):** rejected at $1,414, fading to $1,300–$1,330.
v1 called the relief bounce off the Dec 5 flush to $1,243 — by the Dec 6
afternoon that bounce had already happened (ETH ~$1,400, high $1,424) and
stalled exactly at the $1,414 Dec 4 close, where the breakdown started.
v2 argues the bounce is spent: it ran on short-covering, not fresh spot
demand, funding has reset to neutral after the $3.76B cascade (no squeeze
fuel left), and Monday brings real flow back with sellers defending the
breakdown level while ETF outflows ($69.95M) drain the bid. Wrong if ETH
closes above $1,424.

Run locally:

```sh
python3 main.py   # writes /output/entry.txt
```

Pure stdlib, no network, no secrets, deterministic.
