# Q7: automatic search over whole programs

Session r2-super. Hypothesis: an automatic search finds a non-local gain, a candidate at or under 12,727 with 0 differences.

**Not reached.** The best exact file from this session is 12,769 on our own design, and 12,715 from ramosn's 12,701, which costs more than its seed.
From the first seeds, the 217 to 221 byte family, the search never beat the best file already known. It helped once it was given new designs.

## The tool

`candidates/r2-super/` (Rust, `src/`). It holds a term tree, a costed evaluator that gave the same price as `lab/cost.py` on every seed I compared, and an annealing search with rewrite moves and random edits.
A candidate is priced first, then run against known counterexamples, then against all recorded cases.

Cases: 491,707 transaction groups (68,619 allowed), written by `dump.py`: awards, refunds, grid 97,740, redeem 147,200, marker 567, samekey 144, datumwinner 11,040, ledger 30,000, fuzz 60,000, swapped credentials 25,000, and about 120,000 targeted and decorated ones.

To check a file, from `candidates/r2-super/`: `python3 tok.py F.src > F.tok; ./target/release/superopt check F.tok`. It took 2 to 40 seconds, depending on machine load.

## What each step saved

| Step | Award | Bits | Steps | Found by |
|---|---|---|---|---|
| Seed `n2-cleanroom/b15.sq.src` | 13,047 | 1773 | 353.7 | session n2-cleanroom |
| `12981-1765-re.src` | 12,981 | 1765 | 352.7 | search |
| `12938-1757-rf.src` | 12,938 | 1757 | 351.7 | search |
| One `search g` helper for the signer and payout loops (`12903-1750-hand.src`) | 12,903 | 1750 | 354.2 | hand |
| Lovelace reader used as a case branch (`12816-1739-hand.src`) | 12,816 | 1739 | 350.2 | reader from n2-cleanroom, combined by hand |
| Shared list walker; the success branch `(\ _ unit)` absorbs the tail that `case` passes (`12769-1723-hand.src`) | 12,769 | 1723 | 356.2 | hand |
| One padding bit (`12769-1722-rk.src`) | 12,769 | 1722 | 356.2 | search |

So the search itself gave 109 lovelace (13,047 to 12,938), and the rest came from hand edits and other sessions.

## Best exact file per design

"Ours" are in `candidates/r2-super/found/`; the others are under `candidates/`. All rows have 0 differences on the 491,707 groups.

| Design | File | Award | Bytes |
|---|---|---|---|
| ramosn, 19:41 UTC | `public/ramosn-1941.src` (theirs) | 12,701 | 217 |
| Same, 4 bits smaller, 1 step slower | `12715-1715-rs.src` (ours) | 12,715 | 217 |
| Both loops inline | `n2-cleanroom/m1.pm.sq.src` (theirs) | 12,746 | 220 |
| Walker plus `search` | `12769-1722-rk.src` (ours) | 12,769 | 218 |
| Input loop around everything | `n2-cleanroom/e1.pm.sq.src` (theirs) | 12,776 | 218 |
| `search` without the walker | `12816-1739-hand.src` (ours) | 12,816 | 220 |
| Clean-room, separate loops | `12938-1757-rf.src` (ours) | 12,938 | 222 |

The walker design is cheapest in `n2-cleanroom/d4.src` (theirs, 12,755, 218 bytes): the same program with a different self-award check. Also 0 differences on the 491,707 groups.

Python tests, 0 differences on each of `12715-1715-rs`, `12769-1722-rk`, `12816-1739-hand` and `12938-1757-rf`: samekey 144, datumwinner 11,040, marker 567, ledger 8,000, redeem 147,200, grid 97,740, fuzz 20,000. Output: `candidates/r2-super/final-checks.txt`.
**Not run on any of our files: the official judge (`bin/measure`).** This entry has no run row.

## What did not work

Search:
- gigsy-217 family (inexact): nothing under 12,856.
- `r2-ledger/exact-red.src` (13,177): reached 13,135 in about a minute, then nothing better in about 50 million proposals.
- ramosn-221 (13,002): nothing better in about 35 million proposals.
- ramosn-1941 (12,701): nothing better in about 17 million proposals over 8 minutes, most of them shared with four other seeds.
- d4, e1, e2 and g1 from n2-cleanroom: nothing better, in 1 to 7 minutes each on a machine at load 70 to 210. That is too short to rule much out.

By hand, all priced:

| Change | Result |
|---|---|
| Remove `first` by nested `open` | 12 more bits, 3 fewer steps |
| Return the lock as `[#equalsData lock]` | same bits, 1 more step |
| Case on the redeemer's fields first, tag check last | exactly equal |
| Separate loop helper `go` | 12,755 to 13,145 |
| Walker hands each step a ready continuation | 8 fewer bits, 39.5 more steps |
| Signers from `dropList 7`, range fetched again in the refund | 40 more bits, 4 fewer steps |
| Both loops inline in ramosn-1941 | 12,701 to 12,834 |
| Unit made once at the top | 12,755 to 12,901 |

## Unsafe or inexact files to keep out

- `orch/final-h.src` (12,609): samekey 4 differences. It refuses an award to a script whose hash equals the poster's key hash.
- `n2-below/found/ZERO-13133--1767.src`: marker 3 differences.

## Next

1. A cheaper exact test that the winner is not the poster. Dropping the tag part saved 48 bits in one design, so that is the most there is to gain there.
2. Steps inside the list loops: one small walker change cost 39.5 steps.
3. A longer search from ramosn-1941 and m1 together. m1 is 1 bit over a byte boundary, worth 44.
