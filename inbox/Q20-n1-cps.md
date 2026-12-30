# Q20 (n1-cps): searches threaded by continuation: loses

Verdict: refuted. Best safe result 13,163 (c6r, not threaded, only borrows the "hit returns the element" part); best safe
fully threaded result 13,918 (c9ir). The record is 12,856 and the target 12,727. Nothing reached 12,856, so there was no
`--full` run and no measured run. "Safe" below means 0 quick diffs, nothing stronger.
Sources and generator: `candidates/n1-cps/` (`gen.py` writes every c* file; h1, h2, t1, t2 are by hand).

Idea: a hit calls a continuation K with what it found and K runs the next search; a skipped input wraps K in the
credential comparison, so the one-lock check is a failing case around the rest of the contract.

| file | shape | award | bits | steps | quick diffs |
|---|---|---|---|---|---|
| gigsy-217 | record | 12,856 | 1719 | 352 | 0 |
| c2r | input, signer, payout; flag picks whether a skip wraps K; own refund continuation | 14,240 | 1911 | 396 | 0 |
| c8r | signer, input, payout; refund is another continuation of the lock search | 14,284 | 1919 | 396 | 0 |
| c9r | c2r, but refund and award share one continuation, refund answers unit | 14,020 | 1871 | 396 | 0 |
| c9ir | c9r with own value read inside the payout test (no let) | 13,918 | 1847 | 398 | 0 |
| c6r | direct style, hit returns the element itself, flag only on the way up | 13,163 | 1751 | 367 | 0 |
| UNSAFE-c9ir | c9ir without the extra-redeemer-field check | 13,744 | 1816 | 392 | 9 |
| UNSAFE-c3r | flag replaced by an accessor A; skip needs A h != A found | 14,192 | 1885 | 403 | 10 |
| UNSAFE-c4r | no wrapper: K searches the tail for the same credential, nil answers K | 14,344 | 1874 | 432 | 10 |
| UNSAFE-c5r | c6r without the extra-field check | 12,990 | 1720 | 361 | 9 |
| UNSAFE-h1 | direct style with accessor A, no flag, refund shares the final read | 13,011 | 1705 | 372 | 32 |
| UNSAFE-h2 | record, tag picks equalsData or the time test, no field check on refunds | 12,870 | 1719 | 354 | 10 |

UNSAFE-c7 (a per-search function applied to the hit) fails a priced award; its arguments no longer line up with
(winner, nil). Not repaired: the count was about +25 bits before that fix.

## Why it loses (hand count, bits; the totals above are exact, this split is not)
- Won: hit 59 -> 28 (-31); `let funded` 8 -> K's lam 4.
- Lost: carrying K through the recursion about +24; the skip wrapper names its argument and calls K (+16 to +32 against the
  record's let of z); a K lam and an argument app for each of three searches (+24); own output is re-read from the input
  inside K (+16 to +32); the payout needs a third f0 (+16).
- The 172-bit flag block does not go away: its 123 bits of comparison are needed when the credential is read this way.
  Only about 57 are plumbing.
- The record already gets most of the benefit: signers and payout return straight into the final equalsData, so only
  `funded` and `datum` are lets.
- The flag also refuses extra redeemer fields: `case fields` hands (winner, nil) and nil is c. Not reading c on a hit lets
  `Award{winner, extra}` through, which the real contract refuses. Restoring that costs 31 bits.
- Flag as accessor (h1): identity is a valid accessor for signers and outputs (a skipped element equal to the found one
  would itself have been the hit). But own value and winner sit one level deeper: +20 steps, and it is still 155 over the
  record with the extra-field checks missing on both redeemers.
- Steps rise too (+44 in c2r): no value is read fewer times, and each K is one more application.

## Safety note
When a hit returns the element instead of v, the "underpaid" marker `datum` becomes unsafe: a winner equal to the datum is
"paid" by an underpaid output (4 quick diffs in the UNSAFE-*-datum files). `red` fixes that here (0 diffs): a redeemer
cannot equal its own field. The brief calls `red` unsafe in general, so check it with --full before relying on it.

## Small tricks tried on the record
- `ada` let as `(\ x [#lookupCoin $ $ [#unValueData [f1 x]]])` (t1-val): -5 bits, +12 steps, 12,933, 0 diffs. Only useful
  in a design that is a few bits short of a byte.
- `red` as marker in the record (t2-red): same bits, 12,862, 0 diffs.

## Open
A flagless find that keeps own output at its present depth and still consumes the nil after winner. By my count a separate
nil parameter adds about 59 bits to h1, so I did not build it.
