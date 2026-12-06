#!/usr/bin/env python3
"""Call the Bitcoin number — make.fun micro contest.

Writes one Bitcoin price call to /output/entry.txt: a definite price
number for 00:00 UTC on 8 December 2026 plus one sentence of reasoning.

Live anchor at build time (2026-12-06 ~13:20 CST): BTC ~$43,900,
down ~27% over 7 days after a washout from ~$59,000 (Dec 3) to ~$43,000.

Candidates considered (all one number + one sentence):
  1. $46,850 — oversold bounce: forced sellers spent at $43k, dip-buyers
     plus short-covering lift price toward the $47k breakdown shelf.
     WINNER: complete causal chain, checkable specifics (27%, $16k,
     $43k, $47k), and the +6.7% move fits a post-flush bounce.
  2. $41,300 — cascade continues through $42k support on ETF
     redemptions and margin calls. Weaker: no evidence dip-buyers
     are absent; the flush already cleared the most leverage.
  3. $44,150 — consolidation near $44k as the cascade exhausts.
     Weaker: a near-flat call names no driver strong enough to
     explain why price stops exactly there.
  4. $48,200 — violent short squeeze on negative funding into thin
     weekend liquidity. Weaker fit: +9.8% in ~36h needs a squeeze
     the evidence does not yet show.
  5. $43,000 — price pins where the Dec 3 cascade bottomed.
     Weaker: "balanced" is a non-driver; no causal chain.
"""

import os

ENTRY = (
    "Bitcoin: $46,850 at 00:00 UTC on 8 December 2026. "
    "After a $16,000, 27% flush in three days liquidated overleveraged "
    "longs and triggered ETF outflows, forced sellers are spent at "
    "$43,000 and dip-buyers plus short-covering lift price back toward "
    "the $47,000 breakdown shelf."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    assert text.strip(), "entry must not be only whitespace"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
