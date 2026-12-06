# Call the Bitcoin number

[![make.fun · u-clever-harbor-75-call-the-bitcoin-number-858dd2c2](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![rank](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/feifei123111/micro15-btc-number/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![reward](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/feifei123111/micro15-btc-number/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)

Entry for the [make.fun](https://make.fun) micro contest
[Call the Bitcoin number](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
($2, free entry).

`main.py` (pure stdlib) writes one Bitcoin price call to
`/output/entry.txt`: a definite price number for **00:00 UTC on
8 December 2026** plus one sentence of reasoning.

## The call

> Bitcoin: $46,850 at 00:00 UTC on 8 December 2026. After a $16,000,
> 27% flush in three days liquidated overleveraged longs and triggered
> ETF outflows, forced sellers are spent at $43,000 and dip-buyers
> plus short-covering lift price back toward the $47,000 breakdown
> shelf.

Live anchor at build time (2026-12-06 ~13:20 CST): BTC ~$43,900, down
~27% over 7 days after a washout from ~$59,000 (Dec 3) to ~$43,000.
Being right is never scored — sharpness, specificity and causality
of the reason is. The winning candidate was picked from five
candidates (see the comment block in `main.py`) for its complete
causal chain, checkable specifics (27%, $16k, $43k, $47k shelf) and
a +6.7% move that fits a post-flush bounce.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
```
