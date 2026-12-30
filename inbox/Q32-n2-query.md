# Q32 (n2-query): the contract as a relational query

Verdict: refuted. Best new exact plan is 13,179, against 13,135 for `candidates/lead-b/zero-best.src`, which the enumerator does not beat.
Target was 12,727. Nothing was under 13,135, so there was no `--full` run and no measured run. "0 diffs" means the quick test only (2,896).

`candidates/n2-query/plan.py` writes 168 complete exact contracts (7 anti-joins x 2 payout joins x 3 self-award placements x datum let or
inline x 2 lovelace readers) and prices each exactly with `lab/cost.py`. `more.py` adds plans outside that product.
Limits: templates were not re-tuned for let order (base template 1773 bits, zero-best 1767), so differences under about 10 bits mean nothing.

## Ranked, best of each family (all EXACT; 0 quick diffs unless named UNSAFE)
| plan | award | bits | run time | steps |
|---|---|---|---|---|
| zero-best (known): one scan, flag, check on unwinding, filter in key | 13,135 | 1767 | 3,323 | 353 |
| unwind.mark.final: same plan from the template | 13,179 | 1773 | 3,323 | 353 |
| own-let-fallback-own: ada compared per output, refund returns the lock | 13,213 | 1773 | 3,357 | 356 |
| unwind.mark.insig: self-award as a filter on signers | 13,485 | 1821 | 3,365 | 359 |
| accessor: flagless, one scan, check on unwinding through a second key | 13,551 | 1801 | 3,519 | 373 |
| nested-own-per-output-SAFE: own scan inside the outputs scan | 13,665 | 1829 | 3,501 | 370 |
| unwind.mark.inout: self-award as a filter on outputs | 13,855 | 1853 | 3,559 | 381 |
| quad: first row with my credential is me, nested | 14,334 | 1739 | 4,654 | 507 |
| double: find own, find first with its credential, compare rows | 14,474 | 1800 | 4,442 | 453 |
| doubleref: same, compare references | 14,648 | 1832 | 4,440 | 471 |
| guardfirst: reference selected first, inner scan only for own row | 14,809 | 1840 | 4,557 | 480 |
| count: count rows with my credential, own fixpoint | 16,051 | 2024 | 4,787 | 521 |
| UNSAFE-nested-own-per-output (refund skips one-lock; 53 diffs) | 13,225 | 1749 | 3,501 | 370 |

Not built: "last match is me" needs absence as an answer, and `find` answers absence by failing.

## Why
- UNSAFE-bound-no-antijoin-row: flagless, no one-lock check at all: 11,948 (1592 bits, 3,060). So 779 lovelace is all a flagless plan may
  spend on the anti-join to reach 12,727, and 1,187 to tie 13,135.
- UNSAFE-bound-no-antijoin-double: adds only the second lookup, with its result never checked: 13,923. In this skeleton the second lookup
  alone costs 1,975 (168 bits and 1,051 of run time), so "find own, then look up by credential" is lost before the check is paid for.
- quad pays 2 credential rows when the lock is first and 5 when second: bits fall by 28 to 34, run time rises by 1,331.
- The flagless plan that runs under 3,600 is `accessor`. It loses on bits: an identity accessor for signers and outputs (20 each), and
  31 for the exactly-one-field check the flag did for free.
- Self-award as a row filter: the scan returns Data, and turning it into unit, plus a marker branch, costs 48 bits or more.
- Role exchange is unsafe unless the refund runs the own scan too: the one-lock check lives there.

## Notes
- First `inout` files ignored the search result, so a refund with an extra field passed (10 diffs): UNSAFE-*.inout.*. One `f0` fixes it.
- No trick here combines with zero-best. The flagged scan is already the best plan of this space.
- All 168 plans of the final `plan.py` are EXACT with 0 quick diffs (`allquick.txt`); prices of the top 12 and each family are in `ranked.txt`.
