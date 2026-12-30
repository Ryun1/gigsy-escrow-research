# Q24: search from below the target (n2-below, 2026-12-28): refuted within the budget searched

Price held at 12,727, weighted wrong answers minimised. No program with zero wrong answers was found at or under 12,727, and nothing
exact and cheaper than the program each run started from. Later seeds are other sessions' work: based on ramosn's entry
(`candidates/public/ramosn-221.src`), then r2-super, n2-cleanroom, orch and n2-packer.

## Method (`candidates/n2-below/`)
- `classify.py` names why the real contract refuses or allows each of r2-super's 491,707 test transactions: 49 classes, 60 kept per class,
  plus all 11,607 fake-winner cases (lab/marker.py, lead-b/datumwinner.py).
- `src/below.rs`: r2-super's evaluator (valueContains added). The archive keeps the cheapest program for each set of failing classes. Chains
  run under the cap or lower price at a fixed set of failures. `GRAFT` mode plants library subterms at every position (replace, or apply either way).
- Whole-check deletions by hand (`mk.py`), scored with the same classes.
- `found/UNVERIFIED-*` are the other sessions' exact seeds written back at the same price, not new results.
- Load on the machine was 60 to 216, so chains were short (about 2 M proposals in the longest run). This is weak evidence against multi-edit fixes.

## What removing one whole check buys (from orch/final-f.src, 12,769 exact, 1722 bits)
| Check weakened | Award | Bits | Under 12,727 by |
|---|---|---|---|
| payout amount | 11,917 | 1626 | 810 |
| refund deadline | 11,977 | 1578 | 750 |
| signature | 12,248 | 1674 | 479 |
| one lock, all | 12,342 | 1658 | 385 |
| lock's tokens demanded in the payout (valueContains) | 12,343 | 1656 | 384 |
| one lock, only other staking halves missed | 12,548 | 1706 | 179 |

## Best near-misses at or under 12,727 (all UNSAFE or inexact)
| File | Award | Bits | Lacks |
|---|---|---|---|
| UNSAFE-12653-redtag.src | 12,653 | 1710 | accepts an award carried under tag 1 or more; 7 quick differences |
| UNSAFE-12504-staked.src | 12,504 | 1702 | a second lock with another staking half is accepted |
| UNSAFE-g1-awardtag.src (from n2-cleanroom's g1) | 12,658 | 1726 | as the first row |
| UNSAFE-g1-awardextra.src (from g1) | 12,658 | 1726 | accepts an award with extra redeemer fields |
| UNSAFE-ff-contains.src | 12,343 | 1656 | refuses awards of locks holding tokens unless the tokens are paid too |

## Classes that always remain
On ramosn's base and earlier ones, only dropping a whole job got under the target. On the 12,769 and 12,755 bases a partial gap is enough:
staking halves, or the award's tag. Every in-budget program still failed in at least one of: payout amount, deadline, one lock,
self-award (exactness included), token locks, redeemer shape.

## Trick worth keeping
Dispatch on the field list, not the tag: `(case fields AWARD (case [LE start deadline] tag))`. The refund returns its tag to the outer
`(case .. error lock)`, which then checks tag = 1 for free: 16 bits and 2 steps less, 102 lovelace. The award's tag is then unchecked. The
plain repair `(case tag ..)` costs 18 bits and 2 steps, which gives it all back. A tag check of 9 bits and 4 steps would reach
12,727. The mirror form, `(case tag error LE)` with a one-branch outer `case`, checks both tags for free but leaves the award's extra fields
unchecked; from g1 that needs a nil check of 9 bits and 3 steps, and `(case extra error tag)` adds 11.

## Withdrawn
`found/ZERO-13133--1767.src` used `range` as the underpaid marker: unsafe, a redeemer can name the range as winner. It now holds only a note;
the program is `found/UNSAFE-13133-range-marker.src`. The first case set had only a sample of the fake-winner cases, which is why it passed.

## Single grafts tried from exact programs (cheaper and still exact: none)
ramosn's 13,002: 176,813. 12,815: 98,828. 12,769: 57,921. 12,755 with its staking near-miss: 113,775. Near-misses under the cap: 425,146
(four parents, finished) and 69,950 (12,609 and 12,653, finished); three other passes stopped on time.
