# Attack on swap best-6230.src (30 December 2026)

No hole found when the datum has the described shape. Nothing ran on a node. `swap-6230.hex`, sha256 of the text 5dfe8ca20ac2a736f62f2098ce5d5d77e50f49b40b9774b8e33810e560225518.

Trace: as in `../s5946/memo.md`, with the token's policy and name for the two empty strings. The picked element feeds unValueData, which feeds lookupCoin, which feeds the comparison, and only a comparison that says yes reaches `unit`.

Results: `attack6230.py 20000 b`, 33,694 contexts, 0 different; `scalus.mjs cases.txt`, 9,813, 0 different. 22 of 22 mutants caught; "opener ignores tags" refuses everything, so it's weak evidence. In the first run three mutants were first caught by an empty redeemers map, which the ledger can't make; the second run leaves such contexts out for mutants, and all are still caught.

Not covered: as in `../s5946/memo.md`.
