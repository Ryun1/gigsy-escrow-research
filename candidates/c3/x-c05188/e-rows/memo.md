# Rows for the escrow best-10174 (session c05188, e-rows, 31 December 2026)

**No find.** No set of the rows below gets under 10,173.78 (1,463 bits, run 2,033.78): best-10174 is the cheapest set of them. The nearest other set is n9, 20.8 dearer. No row saves more than 3 bits, and a win needs 8.

**Control passed.** From n9 the solver finds 10,173.78. That's one row away, so it's weak. A harder one passed too: from `s-far` (10,757.71, nine parts changed) it finds 10,173.78 as its best set. So "nothing found" holds for sets of these rows, not for ways of writing that aren't listed.

Measured = built and priced on both scored paths. Every row alone and the best twenty sets went through check.sh: 0 wrong of 14,046, but for the two rows marked *. No verify.sh, no full check.

## The best sets
| Bits | Run | Price | What | Lacks |
|---|---|---|---|---|
| 1,459 | 2,151.2 | 10,291.22 | N named, #sndPair opener: the fewest bits of any set | 4 bits and 73.4 of run |
| 1,460 | 2,130.5 | 10,270.45 | #sndPair opener | 5 bits and 52.7 |
| 1,462 | 2,054.6 | 10,194.55 | n9 | 7 bits, with 23.2 to spend; or 20.8 of run |
| 1,462 | 2,068.4 | 10,208.40 | winner from the fields | 34.7 of run |
| 1,463 | 2,064.5 | 10,204.48 | start, or the refund's record, through O (10,205's form) | 30.7 of run |
| 1,468 | 2,030.3 | 10,214.32 | `#headList` named | 5 bits, and nothing gained but 3.5 of run |
| 1,470 | 2,033.3 | 10,217.32 | deadline by `case`, or the value taken out in the hit | 7 bits |

## Rows, alone on best-10174 (bits, run)
| Part | Way | Change |
|---|---|---|
| context, transaction, option, datum, range, lower bound: each | by hand, two cases | +47, -20.8 |
| | by hand, #dropList by the tag (datum*) | +42, -19.0 |
| | by hand, #sndPair | +44, -8.7 |
| info | two cases; #sndPair | +47, -20.8; +44, -8.7 |
| input in the search | two cases; by the tag; #sndPair; opened twice | +47, -10.4; +42, -9.5; +44, -4.3; +60, +6.1 |
| whole field list named | context; transaction; info; datum; range; bound | +99, +50.2; +75, -15.7; +59, -5.7; +65, -2.1; +80, +21.7; +59, -19.9 |
| info, datum named and read by field | info each; info second by `[O N i]`; datum | +56, -20.1; +53, +48.2; +80, +32.7 |
| opener | #sndPair; by the tag*, info by #sndPair; tag and all fields | -3, +96.7; +39, +3.4; +208, 0 |
| two openings in a row | named; named and dropping what the first leaves | +8, +83.1; +40, +103.9 |
| range closed | bound opened by each path (r1); with a constant `[None]` | +60, -40.7; +83, -58.3 |
| | the range itself opened by each path; with the constant | +120, -81.3; +107, -125.5 |
| redeemer | opened after the datum, round the last case, or inside it | 0, 0 |
| | purpose by `(case cr (\ _ #headList))` (r5 has N named as well) | +12, +29.5 |
| order | range before the datum | 0, 0 |
| info or datum as a value, no leftover [] | each | +13, +21.7 |
| signers' list and rest | by #headList and #tailList | +52, +71.0 |
| refund | through O; whole test under the tag; deadline under the tag | 0, +30.7; +20, +10.4; +20, +10.4 |
| start | by O; #headList of #sndPair | 0, +30.7; +17, +16.4 |
| deadline | by `case` | +7, -0.5 |
| winner | from the fields; opened by O | -1, +34.6; 0, +30.7 |
| credential | fields named; by #dropList (key's tag then proved by the drop) | +20, +10.4; +15, +11.2 |
| datum slot | the redeemer's tag in place of the credential's | 0, 0 |
| outputs | head of tail; two cases | +13, +10.8; +27, +9.9 |
| own value | in the hit; #headList of the tail; two cases; by the tag | +7, -0.5; +20, -20.4; +27, -20.8; +22, -19.9 |
| W | self last; old form; list handed in | 0, 0; +18, +41.5; +18, +41.5 |
| | written out for the signers; the payment; the inputs | +153, -20.8; +153, -10.4; +133, -20.8 |
| | #unListData outside, signers by #headList | +82, +71.0 |
| names | N = `(\ _ #headList)`; `#headList`; both | -1, +20.8; +5, -3.5; +13, +17.3 |
| | "first field of"; the same with N | +16, +41.5; +22, +62.3 |
| | `[#equalsData cre]`; `[#constrData kt]`; `#mkCons` | +5, +13.8; +5, +3.5; +14, +17.3 |
| argument order of the own-reference test | | 0, 0 |

`#headList` named is -3.5 averaged, not the -6.9 in escrow2's table.
At 5.5 a bit plus run every row that isn't a tie is dearer: N by 15.3, `#headList` 24.0, winner from the fields 29.1, O for the start 30.7, `[#constrData kt]` 31.0, the rest 38 and up. No two of these help each other.

## The two leads
**A fifth free use of N: found in the search, but not for this layout.**
- The loop can leave the rest of the list on the stack: `(\ s h (case [test h] (\ t (case t [s s])) N))` in place of `(\ s h t (case [test h] (case t [s s]) #headList))`. With N named it's 3 bits less, for the same run on the scored paths.
- It needs every search to answer with a plain bool. Ours returns the input's fields by `constr 1 res`, which N would drop before taking the head of the wrong list.
- escrow2's fe2 has only bools. With this it's 1,483 bits, 10,343.86 (`fe2-n5.src`, 0 wrong), against 1,487 and 10,323.09: still 20 bits over here.
- Other places: the purpose costs +5 over n9 (r5, built). Datum named with N +58 and info's second field with N +38, against best-10174. Range closed with "first field of" named +64.

**Two throwaway lambdas less: not found.**
- Moved to the end, `(\ _ _ _ unit)`: 0, 0 (built). It moves them, it doesn't remove them.
- Each [] avoided by handing over a value: -4 for the lambda, +17 for `[S [#headList L]]` over `(case L S)`. With `#headList` named still +15 in all.
- An opener for two records that drops the first one's rest: +40 (built).
- N eats a [] for nothing in `[N [] LIST]`, but only where the list wanted lies right behind the []. Here the list behind the upper bound is needed whole.

## Not rows, and why
- **s8h, pick3 and m1's shared opening** let the tag choose the path or its record. Here the fields choose it, so that's another frame; e4-sharing has their prices.
- **m1's constant for datum and script** drops `ex` from the payment, so "nothing after the winner" is no longer proved. Not built. Only the constant [None] is a row; it's right because the ledger always closes a lower bound.
- `cred=drop` and `slot=tag` move a proof. Drop: a script's tag 1 drops its hash, and #headList fails on []. Slot: the redeemer's tag is 0 on any award that ends, because #tailList needs the map.

## How
`parts.py` 34 parts; `solve.py`, `forced.py`, `clash.py` from c-frame; `run2.sh` ten starts (`s-*.txt`), `rows.py` the checks (`rows-*.txt`), `check-twenty.txt`. Ties were taken out after one full run with them (`old-ties.txt`, `now-ties.txt`). Pair sums predicted every built set to 0.00. Everything over 10 s went through slot.sh.
\* `rows/UNSAFE-datum-drop.src`, `rows/UNSAFE-opener-drop.src`: refuse three honest cases with a datum of tag 1 or 3, outside the promised shape.

## Not checked
- Ways not in the table. Large pieces (W, payment, own value) were varied only as listed.
- Combinations inside a group of parts more than 130 to 250 over their start were dropped before the pairs (red, refund, datum, sign and pay in solve.py). Other single parts were all kept.
- Three rows that only work together, except from the ten starts.
- verify.sh, batch budgets, other purposes: nothing here is a candidate.

## What would have to change
8 bits at under 44 of run, or 7 from n9 at under 23.2. The proofs leave little room (escrow2 section 6). The one new lever is the search with its rest on the stack: it pays only if the input's value can be had without `constr 1 res`, some 20 bits cheaper than fe2 does it.

## Correction, 31 December, 15:40 UTC
`solve.py` had an unsound cut: it dropped a partial set when its cost so far was too high, even if parts still to be chosen could bring it down. So "complete" above was too strong. `solve-fixed.py` is without it. All ten starts were run again (`run2-fixed.sh`, `x-*.txt`): same best, 10,173.78, same controls, nothing under it. No table above changes.
