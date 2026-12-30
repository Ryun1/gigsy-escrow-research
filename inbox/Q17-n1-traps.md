# Q17: traps as logic (n1-traps) - refuted within the shapes tried

No candidate at or under 12,727, or under 12,856. The record already uses a trap wherever one is free. Only quick tests were run
(2,896 transactions, 0 differences for every row below). `--full` and the official judge were not run, because nothing beat 12,856.

## Failure modes, run on the judge's own Scalus (`candidates/r2-internals/vm.mjs`)
| Trap | Condition it encodes | Judge |
|---|---|---|
| final value not unit (int, false, Data, function) | a wrong result is a refusal | fails |
| `case` true, one branch | must be false | fails; false passes |
| `case` int, no such branch; negative int | tag in 0..n-1 | fails |
| `case` nil, one branch | list non-empty | fails |
| `case` with too many branches (unit 2, pair 2, bool 3, list 3) | wrong type | fails, even if the branch exists |
| `case` on Data | - | fails at PV11 (planned for PV12) |
| headList of nil, un*Data on another shape, applying a non-function | shape checks | fails |
| unValueData: zero quantity, unsorted or duplicate policy/token, empty inner map, key over 32 bytes, quantity 2^127 | well-formed value | fails |
| unValueData: empty map, negative quantity | - | does NOT fail |
| dropList: negative count, count past the end | - | does NOT fail: whole list, nil |
| dropList: count 2^70 | - | succeeds in the VM at about 9.2e18 cpu, so over any budget; not relied on |

## Already traps in the 217 record
Refund with fields, award without fields, two fields (tail used as the flag), tag 2+, infinite start, missing signer, missing payout,
too early, self-award, second lock. The live two-way branches left are the tag, `c` (twice), the match, and paid/underpaid. Underpaid
cannot trap, because a later output may pay in full.

## Variants (`candidates/n1-traps/gen.py` writes them)
| File | Idea | Award | Bytes / bits | Self-award |
|---|---|---|---|---|
| t2-lovout | lovelace reader as a function of the output | 12,889 | 216 / 1710 | hash |
| t1-callable | find returns the element; `(case c h h)` traps on a second field | 13,163 | 221 / 1751 | hash |
| t1b-errwrap | same, `(case rest error ..)` | 13,397 | 226 / 1784 | hash |
| t4-fields | dispatch on fields; `dropList tag` makes a wrong tag read the wrong tx field | 13,417 | 228 / 1807 | hash |
| t5-marker | paying the poster gets the marker, so self-award traps at nil | 13,660 | 229 / 1815 | hash |
| t6-first | first input under my credential must be me, else `error` | 14,203 | 222 / 1752 | hash |
| t7-quadlov | r2-internals/quad.src plus the t2 reader | 14,019 | 213 / 1686 | hash |
| t2x-lovout | t2 reader in exact-red.src | 13,166 | 222 / 1758 | EXACT |
| t3x-drop | `dropList tag fields` empties a script credential | 13,318 | 227 / 1799 | EXACT |

## Why it loses
- Removing the flag `c` from the result saves 47 bits but adds 48 (three 16-bit accessors), and the second-field check then costs 31 more.
- The final `(case [equalsData A B] unit)` is only 16 bits beyond its comparison. t5 moves the comparison into the payout key and still
  needs unit at the end: +96.
- t2-lovout is 9 bits smaller but 12 steps longer: -44 for the byte, +77 of run time. It pays only if another change frees bits too.
- The quadratic one-lock check is the smallest code (213 bytes) but costs about 1,340 lovelace more run time than the record.

## Exactness (key or script credential)
Reading the constructor tag costs more than rebuilding the key credential: +80 bits with a tag trap or `dropList`, against +50 real bits
for `constrData zero [mkCons key nil]` (+56 with byte alignment). Script winners must pass, so a tag that simply traps is wrong.

## Notes
- When find returns the element, the "underpaid" marker must be `red`, not `datum`: with `datum`, t1 accepted an underpaid award
  (4 quick differences). `red` contains the winner, so it can never equal it.
- Ignore `r*-pad.src` (let-order tests, 12,900) and `t2-lov.src`, `t2x-lov.src` (broken, do not parse); the delete was refused.
- Open: t2-lovout combined with another session's bit saving. Not tried: traps in a design without a shared `find`.
