# Q16: the found lock as an object (refuted)

Idea: the input search returns a closure holding what later steps need, so `funded`, the lovelace reader and the credential
comparison become one term. Best safe result is 12,874, 18 worse than the record, and already known. Target was 12,727.

`candidates/n1-object/gen.py` writes every file. Quick test = 2,896 transactions. `--full` was not run: nothing reached 12,856.

| File | Shape | Award | Bits vs 1719 | Steps (352) | Quick diffs |
|---|---|---|---|---|---|
| v7-cred | one credential reader, 4 uses (same as r2-value/ff-216) | 12,874 | -8 | 361 | 0 |
| v1-lov | one lovelace reader for lock and outputs (same as r2-value/lovfn) | 12,933 | -5 | 364 | 0 |
| v8-cred-lov | both readers | 12,952 | -13 | 372 | 0 |
| v2-lov-part | lovelace reader closed over the partial lookupCoin | 13,010 | +16 | 362 | 0 |
| v5-fields | hit returns the output's field list | 13,273 | +76 | 350 | 0 |
| v6-tester | hit returns `\g [g own]` | 13,321 | +64 | 367 | 0 |
| v14-flag-object | flag `c` is a constr holding the check and the reader | 13,395 | +87 | 360 | 0 |
| v4-constr | hit returns constr of [equalsData cred] and [lessThanEquals lovelace] | 13,666 | +100 | 382 | 0 |
| v10-tail-cred | hit hands (h, tail) to a second search, credential key shared | 13,843 | +90 | 413 | 0 |
| v9-tail | same, key written twice | 13,845 | +98 | 407 | 0 |
| v3-pair | Scott pair of the two partial builtins | 13,987 | +100 | 419 | 0 |
| UNSAFE-address | compares whole addresses, misses locks with another staking half | 12,614 | -32 | 343 | 52 |

Exact self-award (winner's whole credential compared, not only its hash):

| File | Shape | Award | Bits | Quick diffs |
|---|---|---|---|---|
| r2-ledger/exact-red | baseline | 13,177 | +56 | 0 |
| v12-exact-lov-first | baseline with the shared lovelace reader, bound before `find` | **13,166** | +39 | 0 |
| v11-exact-lov | same, bound after `find` | 13,210 | +43 | 0 |

## Why it loses
- Two facts about the lock are needed later: its credential (skip branch) and its lovelace (outputs). The raw output already
  carries both, and each is read with 16-bit `f0`/`f1` steps. An object moves those reads, it does not remove them.
- Moving `[f0 [f0 z]]` and `equalsData` (47 bits) into the hit costs the same 47 bits there. Carrying the second fact then adds
  a pair, two selectors and a third spelling of `[f0 [f0 [f1 h]]]` or `[f1 [f1 h]]`: about +100 bits.
- One closure cannot answer both questions. Failing on the lock's own credential would refuse a legal output back to the
  contract, so the object needs a selector.
- The shared lovelace reader saves 5 to 17 bits but re-runs `lookupCoin $ $` on every use: 12 steps, about 77 lovelace.
- The flag cannot become a closure in all three calls: for outputs it is the empty tail of the redeemer's fields. That is free
  and also checks there is exactly one field.

## Open
Nothing in this family by hand. For an exact entry, v12 is 1,758 bits; 7 fewer bits at equal steps saves the next byte.
