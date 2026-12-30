# Q15: one-lock by symmetry breaking (n1-symmetry): refuted

Idea: with two locks it is enough that one run refuses, so look for a one-sided relation P(own, other) that costs less than the
record's check. Generator `candidates/n1-symmetry/gen.py`, two/three-lock test `candidates/n1-symmetry/pairs.py`.

## Why it cannot win on the order
- The record already is a leader election: P = "an earlier input has my credential". The order comes from the list and costs 0 bits.
- Proof that P is enough. Input references are distinct and every run sees the same input list. Take locks A before B. B's run
  finds B by reference after skipping A, and on the way back compares A's payment credential with B's: equal, no branch, refusal.
  It uses only position and payment credential, and it runs inside the strict `funded` let, before redeemer dispatch. So award or
  refund, equal amounts, staking half and datum do not matter. With n locks, all but the first refuse. A single lock meets no
  equal credential, whatever sits beside it.
- What P must read. Two runs whose locks have equal datum, redeemer and amount differ only in their own reference, so P has to
  use the reference or the position. Swapping the other input's script hash for another contract's flips the answer, so P has to
  compare the credential of an own input with that of another input. The own hash is found only in the inputs.
- So an equality and two credential paths are needed in every version: 25 + 60 + 44 bits. The rest is binder and result (20)
  and the flag `c` that keeps signers and outputs out (31). That makes the 180-bit check; only the last two parts can shrink.
- Removing that flag for nothing (`UNSAFE-no-flag-floor.src`, not a working contract) gives 1688 bits, 214 bytes: about 12724 with
  the record's run time, so even a free replacement lands only just under 12,727.

## Variants (quick = differences of 2,896; pairs = differences of 7,344 with 1, 2 or 3 locks)
| file | tie-break | award | bits | steps | quick | pairs |
|---|---|---|---|---|---|---|
| order-earlier (the record) | earlier input | 12,856 | 1719 | 352 | 0 | 0 |
| g-scrutinee (= r2-onelock/shared-f0f0) | same, f0 f0 shared | 12,877 | 1709 | 362 | 0 | 0 |
| poison-flagged | equal returns a reference, value reader fails | 12,944 | 1732 | 352 | 0 | 0 |
| own-loop | inputs get their own loop, no flag | 13,309 | 1807 | 347 | 0 | 0 |
| own-loop-field-check | same, field check at the winner | 13,339 | 1812 | 345 | 0 | 0 |
| ne-both-sides | one "must differ" for self-award and locks | 13,751 | 1795 | 400 | 0 | 0 |
| leader-first | search accepts only the first of its credential | 14,174 | 1731 | 494 | 0 | 0 |
| UNSAFE-refund-only | check only in the refund's dummy operand | 12,481 | 1699 | 322 | 215 | 1,249 |
| UNSAFE-poison-unflagged (= r2-onelock) | as poison, no flag | 12,958 | 1705 | 370 | 195 | 0 |
| UNSAFE-distinct-by-q (= both-sides-key) | projection as argument | 13,318 | 1761 | 373 | 4 | 0 |
| UNSAFE-order-earlier-and-amount | earlier and by amount | 14,440 | 2003 | 352 | 64 | 3,472 |

`leader-then-ref.src` is a broken draft (fails priced awards); ignore it. No candidate beat 12,856, so --full and `ar measure` were not run.

## What the cheap ones lack
- Award/refund split: two awards both skip the check. It needs the check on the award path too, which is the whole cost again.
- `funded` as the order: it adds a second comparison and leaves pairs unrefused when the earlier lock is not the larger one.
- unflagged poison: `f0 f0` runs on signer bytes, so a poster who is not the first signer is refused wrongly.
- distinct-by-q: returning the element accepts a winner equal to the datum marker when the output is underpaid.
- Self-award and one-lock share an operator (hash f0 f0 [f1 purpose] = poster), but the signer search then needs its own place.
- In all 2,592 two-lock transactions the record has at most one accepting run: 2,160 with exactly one (the first lock).

## Open
Only a comparison that is harmless on signers and outputs without a flag could reach the record from here. Not proved impossible.

## Exact contracts (brief, update 2), from `n1-object/v12-exact-lov-first.src`: `candidates/n1-symmetry/exact.py`, quick 0 each
exact-base 13,166 (1758) | exact-scrutinee 13,169 (1758) | exact-g 13,254 (1766) | exact-ne-address 13,633 (1822) | exact-ne-output 13,706 (1822)
- One runtime comparison cannot serve both tests: an award must fail if EITHER pair is equal, and one equality only says that BOTH are.
- One piece of code for both costs 64 bits more: the shared part is only `case` + equalsData (25 bits), while a definition and two
  calls with three arguments cost more than that. Every operand still has to be written out at its call.
- With the flag removed for free the exact file is 219 bytes, about 13,034: one-lock work alone cannot bring it to 12,727.
