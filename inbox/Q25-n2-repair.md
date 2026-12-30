# Q25 (n2-repair): combine unsafe savings, one shared repair

Verdict: refuted within the shapes tried: no unsafe combination leaves room for its repair, on any of the five bases (13,135, ramosn's
13,002, 12,938, 12,816, 12,769), and nothing exact came out cheaper than the base it started from. `--full`, the official judge and `ar measure`
were not run. Files: `candidates/n2-repair/` (`matrix.py`, `mk2.py`, `shared.py`, `ramo.py`, `clean.py`, `fin.py`, `finf.py`, searches in
`repair.py` and `part2.py`). Prices come from the judge's machine; "diffs" are quick-test differences.

## On `candidates/orch/final-f.src` (12,769, 1722 bits, 3,177 of run time). Budget = 12,727 minus price
| Removed | Award | Bits | Run | Holes | Budget | Known repair |
|---|---|---|---|---|---|---|
| C token-blind payout (valueContains) | 12,343 | 1656 | 3103 | tokens | 384 | 742 (floor 523 in size alone) |
| K staking half (whole address) | 12,549 | 1706 | 3045 | staking | 178 | 220 |
| X both redeemer field checks | 12,667 | 1706 | 3163 | extra field | 60 | 102 |
| E exact winner (hash only) | 12,518 | 1674 | 3190 | script winner | 209 | 251 |
| O one-lock check | 12,342 | 1658 | 3102 | two locks | 385 | 427 |
| C+K | 12,078 | 1636 | 2970 | tokens, staking | 649 | 962 |
| C+X | 12,197 | 1633 | 3089 | tokens, extra | 530 | 844 |
| C+O | 11,872 | 1587 | 3028 | tokens, two locks | 855 | 1,169 |
| K+X | 12,403 | 1682 | 3031 | staking, extra | 324 | 366 |
| C+K+X | 11,933 | 1613 | 2957 | tokens, staking, extra | 794 | 1,064 |
| C+X+O | 11,726 | 1564 | 3014 | tokens, two locks, extra | 1,001 | 1,271 |
Savings add up to within a lovelace or two where no byte edge interferes. So every row needs a repair 42 cheaper than the known one,
and every row with C needs about 270 to 360 off. (12,938: `clean.out`; 12,816: `fin.out`; same picture.)
Trick found, `idhit.src`: search's hit returns `(\ _ y y)` instead of `(\ _ unit)`. The award then hands its leftover redeemer fields straight
to it (no `extra` binder, no `(case .. extra)`), and the signature search gets `unit`. EXACT, quick 0 diffs, 2 bits smaller before the `$`,
one step longer. As written 12,776 (1722 bits); best let order 1720 (12,776). One more bit gives 217 bytes, about 12,732; one bit
and one step give about 12,725. In the order `idhit-pad8.src` (1727 bits) any single bit removed before the `$` drops a whole byte.

On `orch/final-g.src` (12,755; tag-sensitive head instead of a rebuilt credential) the same trick is `idhit-g.src`: EXACT, quick 0 diffs, 12,762,
3,170 of run time. Its best let order is 1724 bits against 1726 for final-g. At 1719 bits it would be 12,718, a record: in the 1727-bit order that
takes 5 fewer bits before the `$` (by pad arithmetic, not built). No 5-bit saving was found by hand, and no search was run on it.
`pads.py FILE` lists the size of every let order. No repair budgets were worked out on final-g.

## On ramosn's skeleton (13,002, 1750 bits). This part is based on ramosn's entry, `candidates/public/ramosn-221.src`
| Combination | Award | Bits | Holes | Budget to 12,871 / 12,727 | Repair: known / floor |
|---|---|---|---|---|---|
| F fused final comparison | 13,002 | 1750 | empty | -131 / -275 | saves nothing here; closed: 13,134 |
| A whole address | 13,228 | 1798 | staking | -357 / -501 | dearer than `cred`, which already is a 12-bit variable |
| W whole output compared | 12,724 | 1718 | staking, and any two locks that differ in amount, datum or tokens | 147 / 3 | 278 / 278 |
| C valueContains | 12,412 | 1648 | tokens | 459 / 315 | 652 / 647 |
| O no one-lock check | 12,239 | 1649 | two locks | 632 / 488 | 763 / 647 |
| C+A | 12,637 | 1696 | tokens, staking | 234 / 90 | - |
| C+W | 12,133 | 1616 | tokens and W's | 738 / 594 | 930 / 925 |
| C+O | 11,604 | 1547 | tokens, two locks | 1,267 / 1,123 | 1,415 / 1,294 |
Every pair with F costs the same as without it and adds the empty-award hole. C with the token cut is safe on the quick test at 13,064 (1745 bits).
- Floors: tokens = 95 bits (Q18's minimum) plus the cut's 124 of run time. Two locks = `[#equalsData [cred a] [cred b]]`, 75 bits, plus the check's
  235 of run time, no glue. These are estimates, not proofs.
- No budget covers its floor. C+O is closest (27 short of 12,871), but it needs one term that does both repairs.
- `cred` made the one-lock check much cheaper (763, was 1,257) and exactness nearly free, so the unsafe versions save less than before.
- One idea counted, not built: gather the ADA entry of every input with my credential into one Map. A second lock repeats the key "" and
  unValueData fails, so one term closes tokens and two locks. It still compares credentials and needs its own loop: about 430 bits by hand count, over 2,300 lovelace, against 1,267.

# The old base, 13,135
## The savings, one by one (exact design, base 13,135 = `lead-b/zero-best.src`)
| Saving | Off | Transactions it gets wrong | Cheapest known repair |
|---|---|---|---|
| C valueContains | 593 | award where the lock holds a token the payout lacks: refused, should pass | cut the lock to its ADA: 97 bits, about 650; 95 bits is the exhaustive minimum (Q18) |
| A whole-address one-lock | 242 | two locks with different staking halves: passes, should fail | two `f0` steps: 32 bits, 242 |
| F fused final comparison | 44 | redeemer Constr 0 []: passes with no payout and no deadline | `(case tag error range)`: 23 bits, about 126 |
| N search returns the element | -128 (saves nothing in exact form) | award redeemer with an extra field: passes | field check, 19-31 bits |
| O no one-lock check | 1,257 | any two locks | the check itself: 1,257; its comparison alone is 123 bits (Q18) |
| H hash-only winner | about 305-405 | award to a script with the poster's hash bytes: refused, should pass | 50 bits; not allowed now |

Other UNSAFE files are dearer than 13,135, or are one of these again. Not covered: `r2-value/UNSAFE-f0-outside-marker` 12,779 (pays
nobody), `n1-symmetry/UNSAFE-refund-only` 12,481 (O on awards only).

## Combinations, exact form
Budget = 12,727 minus price. "Least repair" adds a floor for each hole: tokens 647 (95 bits plus the run time of the 97-bit cut),
staking 242, empty 126, extra field 105, two locks 891 (123 bits plus about 215 of run time, estimated; no glue, known total 1,257).
| Combination | Award | Holes | Budget | Least repair |
|---|---|---|---|---|
| F | 13,091 | empty | -364 | - |
| A | 12,893 | staking | -166 | - |
| A+F | 12,849 | staking, empty | -122 | - |
| A+F+N | 12,889 | staking, empty, extra | -162 | - |
| C | 12,542 | tokens | 185 | 647 |
| C+F | 12,501 | tokens, empty | 226 | 773 |
| C+F+N | 12,496 | tokens, empty, extra | 231 | 878 |
| C+A | 12,303 | tokens, staking | 424 | 889 |
| C+A+F | 12,259 | tokens, staking, empty | 468 | 1,015 |
| C+A+F+N | 12,254 | tokens, staking, empty, extra | 473 | 1,120 |
| O | 11,878 | two locks | 849 | 891 |
| O+F | 11,834 | two locks, empty | 893 | 1,017 |
| O+N | 11,758 | two locks, extra | 969 | 996 |
| C+O | 11,244 | tokens, two locks | 1,483 | 1,538 |
| C+O+N | 11,123 | tokens, two locks, extra | 1,604 | 1,643 |
All 48, hash-only included, are in `matrix.out` (its lookupCoin rows bind the reader early and are up to 34 dearer than here).
- Savings add up almost exactly (within a byte), so a combination alone never creates slack.
- Every C combination without O leaves 473 or less, under the 523 that the token cut costs in size alone. Sharing can't save those.
- The O rows miss by only 27 to 124 at the floor, before any glue. So they need one term that does part of two repairs; none was found.
  The floors rest on Q18's searches and on run-time estimates: this is an argument, not a proof.

## Shared repairs built on the old base
| File | Term | Award | Holes left |
|---|---|---|---|
| s-R-fused-K | `R x = Constr 0 [x]` checks tag, field count and exact self-award in one function | 13,949 | none |
| s-R-tagtop-K | same, tag dispatched at the top | 14,058 | none |
| s-cut-CKSVX0 | contains plus token cut | 13,197 | none |
| s-cut-CAFVX0 | contains plus token cut, whole address, fused comparison | 12,911 | staking, empty |

## Searches for one-place repairs (`repair.py`, filtered by failing cases first)
| Seed | Limit | Coverage | Hits |
|---|---|---|---|
| old base, F | 13,134 | every generated edit within 1767 bits (126,167) | 0 |
| old base, F+N | 13,134 | 63,262 tried, 55% of the edits | 0 |
| ramosn, base | 12,962 | 16% (time limit) | 0 |
| ramosn, W, inside `find` | 13,001 | 40% (time limit) | 0 |
| 12,816, X, inside the redeemer part | 1727 bits | 10% (time limit) | 0 partial or full |
| idhit-pad8, any edit 1 to 22 bits smaller | 12,768 | stopped on request before it reported anything | - |
Control: the known repair of F is among the generated edits, and the filter accepts it. Two-place repairs were not searched.
The runs on A and A+F of the old base were stopped unfinished when the base changed, so they say nothing.
