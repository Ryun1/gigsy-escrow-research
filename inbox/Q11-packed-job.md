# Q11: one packed per-call value for find instead of k, v, c

Refuted: no packed design beats 12,856. Files in `candidates/q11-packed/`; prices from `lab/cost.py`, hash-only.

| Design | Bits | Steps | Award |
|---|---|---|---|
| 217 | 1,719 | 352.3 | 12,856 |
| Caller supplies the whole loop (`S-best`) | 1,823 | 312.8 | 13,160 |
| Flag picks the miss handler once (`P4-once`) | 1,767 | 368.0 | 13,228 |
| Signers and payouts share a step (`S2-two`) | 1,795 | 347.0 | 13,265 |
| Step gets the item and a delayed recursion (`P5-thunk`) | 1,807 | 355.8 | 13,370 |
| Handlers in a constr (`P3-constr`) | 1,899 | 381.7 | 14,071 |

Why: the flag costs about 96 bits and already includes the exactly-one-field check. A packed job goes in all three calls and needs that
check written out (about 22 bits).

By-product: a cheaper exact check of the winner's credential, `candidates/q11-packed/exact-listdata.src`, 224 bytes, 13,157.
The outer f0 becomes `(case [#unConstrData [f0 W]] (\ t (case t #headList #listData)))`: a key gives its hash, a script gives a list,
which never equals the poster's key. Official judge SAFE on 274; 0 differences on 20,000 fuzz, 8,000 ledger, 147,200 redeemer,
567 marker and 144 samekey cases (all rerun by the lead), and 97,740 grid cases (run once, by the worker).
