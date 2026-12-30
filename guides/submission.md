# Submitting

1. `lab/grid.py`, `lab/marker.py`, `lab/redeem.py` and `lab/ledger.py` (fills in the redeemers map, mint, certificates and
   reference inputs, which `lab/fuzz.py` leaves almost empty) must show 0 differences, and `bin/measure --src candidates/X.src` must say `ok`: official judge SAFE, and 0 fuzz differences.
2. `bin/probe-target`: the award must be at or under it (99% of the live record).
3. Build the comment: `/cheaper`, the hex, what changed, credit to the entries it builds on, and the full source.
4. Post with `gh issue comment 20 --repo Ennyw/Gigsy --body-file my-entry.txt`, only with the operator's go-ahead
   (given for Round 1 on 2026-12-28). It goes out under their GitHub name.

Never drop a check to save money, even one the judge misses. The judge has no Award with an extra field, for example;
the real contract refuses it and our fuzzer catches it.
