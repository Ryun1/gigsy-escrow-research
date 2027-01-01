# Escrow: the solver on the frames where false is good (session c05188, e-pick, 31 December 2026)

**No find.** From d6b, from two-a and from a start far off, with pick's frame as one of the rows, the solver ends at the same place: `e-pairs/d6b.src`, 10,182.00 (1,460 bits, run 2,042.0). No set of the rows below comes under it, so none under 10,173.78.
Measured = fractions/price.py's machine; checked = check.sh's cases. Counted = by hand. Run is averaged over the two scored transactions.

## Starts and controls
`parts.py` writes these to the bit and the cent: pick, pick-test-named, pick-open, pick-made, false-plain (e-sign); two-a, two-b, two-t, p-pk (e-tag); d6b, d6b-n, d6a, d6i, d6i-n (e-pairs); d6-J1, d6-O+FO, d6-J1s (e-fetch); d-datum-inside (e-left).
**Control:** from a start with nine parts changed (10,882.09) the solver finds d6b again (`s-far.txt`). From two-a it finds d6b as well (`s-two.txt`).
**The control failed at first, and that found a fault in the solver:** an unsound cut dropped partial sets that a later part could still have made cheap. It was in e-rows and c-frame too. Fixed here. All ten runs of e-rows and the three main ones of c-frame were repeated, with the same best; c-frame's other starts weren't (a note in each memo).

## Fewest run for each size
All exact by the arguments of the memos named. A win needs under 2,077.8 at 1,455 bits and under 2,033.8 at 1,463.
| Bits | Run | Price | Set, from d6b | Lacks |
|---|---|---|---|---|
| 1,453 | 2,232.9 | 10,328.93 | first field through O, opener by #sndPair | 155 of run |
| 1,454 | 2,196.2 | 10,292.19 | first field as a number named (J), #sndPair | 118 of run |
| 1,455 | 2,172.5 | 10,268.45 | two-a, #sndPair | 95 of run |
| 1,456 | 2,124.2 | 10,264.17 | first field through O | 1 bit and 46 |
| 1,457 | 2,093.5 | 10,233.47 | J | 2 bits and 16 |
| 1,458 | 2,069.7 | 10,209.74 | two-a, two-b | 3 bits |
| 1,459 | 2,062.8 | 10,202.78 | `(\ _ #headList)` named | 4 bits |
| **1,460** | **2,042.0** | **10,182.00** | d6b | 5 bits, or 8.2 of run |
| 1,463 | 2,045.1 | 10,185.06 | tail by `case` on the map | 11.3 of run |
| 1,467 | 2,041.5 | 10,225.55 | value in the hit | |
**Cheap rows don't add up:** the rows that save bits (-1, -3, -3, -4) cost 21, 51, 97 and 82 of run, 15 to 32 a bit, and a bit is worth 5.5. J and the first field through O both want the start, so they exclude each other.

## Rows on d6b, alone (bits, run)
| Row | Bits | Run |
|---|---|---|
| J, for deadline and start | -3 | +51.5 |
| first field through O, winner and start | -4 | +82.2 |
| `(\ _ #headList)` named; `#headList` named at the root (ramosn's); both | -1; +8; +16 | +20.8; 0; +20.8 |
| opener by #sndPair | -3 | +96.7 |
| winner from the fields; winner by O; start by O | -1; 0; 0 | +34.6; +30.7; +30.7 |
| tag as the input test's miss | +1 | 0 |
| map's tail by `case` | +3 | +3.1 |
| `[#constrData kt]` named | +5 | +3.5 |
| value in the hit; by tail | +7; +20 | -0.5; -20.4 |
| credential by #dropList | +15 | +11.2 |
| start by #sndPair | +17 | +16.4 |
| a record opened by hand | +42 to +47 | -19 to -21 |
**Rows that cost 1 to 3 bits and save run (your group 1): there is none.** The first row that saves any run costs 7 bits and saves 0.5. e-steps finds the same by counting steps.

## Pick and two-a
| Row | On | Bits | Run | |
|---|---|---|---|---|
| **swap**: the tag picks `[#equalsData cre]` or `[#lessThanEqualsInteger START]`, the path then gives key or deadline | pick | 0 | 0 | a new tie, halfway to two-a |
| award gets the map's tail (9ee18e's count: -6, +39) | pick | +33 | +21.2 | |
| the same on two-a, where the tail is named once: two-t | two-a | 0 | +12.2 | no gain from the shorter pick |
| the picker made outside both paths | two-a | 0 | +26.0 | |
| `(\ _ #headList)` named | pick, two-a | +6 | +20.8 | three uses. No row that brings back two uses costs less than it gives |
| `[#equalsData cre]` named | pick, two-a | +5 | +13.8 | no third use |
| J for start and deadline (`two-a-J.src`) | two-a | +4 | +51.0 | the deadline's list has no `case` to share there |
| #headList handed to the refund | pick | +17 | +6.9 | |
| payment inside the input's test | pick | +24 | +17.3 | |

## A refund's tag, over the frame without it (1,447 bits)
| Proof | Bits |
|---|---|
| two-a's choice | +11 |
| pick's or swap's choice | +15 |
| `(case tag error ..)`, and both payment slots with the tag | +38 |
| path by tag, refund returns its fields | +36 (e-tag); mine at +47 is wrong, see Checked |
| deadline as element `tag` of the datum's fields: list made again; list named | +70; +80 or more |
| redeemer against the flag in `closed` | +68 |
| **one value picked by the tag, `(case tag own START)`** (9ee18e's y): `y-own.src` | **+51**, 10,450.51, 0 wrong of 17,418 |
| the same from the info, `(case tag INFO bnd)`: `y-info.src` | +71, 10,585.78, 0 wrong |
The y rows lose here because the opener already hands over our own reference. As e-tag found, `[#constrData tag ex]` alone doesn't prove an award's tag, so I dropped it as a proof.
A case on the tag costs 19 with nothing in it. It pays only by replacing applications or lambdas both paths have; two-a gets 8 back that way.

## Own reference with the #dropList opener (built before you gave it to 9ee18e)
On d6b: info by hand +32 and +39; from `more` +28 (+27 with the name for `(\ _ #headList)`); from the map's key +35 and +38; the whole key compared +67. The key's rows are cheaper than 9ee18e's +88, since d6a's form has the map open already, but they're still 30 over. Winner's credential straight from the payment's hit, its tag proved by the opener: 0 bits, +31.6.

## #ifThenElse as the ending (9ee18e's oneredeemer)
| Program | Price | Bits | |
|---|---|---|---|
| ift-constr, ift-unit | 10,264.18, 10,267.64 | 1,477 | in the model as frames, reproduced. The run from d6b with them (`s-d6.txt`) is complete: same best, nothing with them within 70 of 10,173.78. A separate start from ift-constr was stopped unfinished |
| the map named over the whole last expression | 10,209.74 | 1,458 | that is two-b, already in the model |
| **the cross you asked for**: tag 1 gives `[deadline]`, opened by `case`: UNSAFE-ift-dl | 10,216.25 | 1,468 | 154 wrong, and already 42 over the limit |
| the same with the award's tag proved in both places of the payment: `cross.src` | 10,315.50 | 1,483 | 0 wrong of 17,418 |
d6b's fallback key can't join it: d6b ends in a comparison, this ends in the map's tail.

## Checked
17,418 cases. The best twenty from d6b and from two-a: all 0 wrong (`check-d6.txt`, `check-two.txt`). Every row alone with what it needs (`rows.txt`): 121 are 0 wrong, 11 are wrong and renamed `rows/UNSAFE-*`:
- Eight with the #dropList opener, or the datum opened by it: refuse 3 cases whose datum has a tag other than 0.
- **`null`** (path by tag, refund returns its fields), 102 let out: its second good branch also takes "winner is the poster". My argument for it was wrong. e-tag's fs-last is another frame and isn't touched.
- **`record` on two-a** (the opener turns the start round), 174 let out: tag 0 without a field compares the poster with the bound, and false is good.
- **the redeemer's tag as the payment's own tag** on d6b, 6 let out: the credential's tag then stands only beside the winner's extra field, so a script winner passes with a hash. Not a row in the runs (it ties). In the datum's place it's right.
None of these is in the table of sizes.

## Not checked
- verify.sh, batch budgets, the full check, a blind attack: nothing came near.
- Rows that only work three at a time, except from the starts far, d6, two and least.
- Choices inside a group of parts that cost more than 130 over the start (60 from the far starts) were dropped before the pairs.
- The starts `twofar`, `bool`, `fs`, `twobool`, `shut`, `drop`, `straight` and `both` in `run2.sh` were written but not run with the mended solver. The ties (`ties`) weren't either.
- W and O only in the forms of e-wo, e-rows and e-steps. e-steps' W tied once (+29, -41.5) isn't in the table; its rate is 1.4 a bit.

## What would have to change
- d6b: 5 bits at under 35.7 of run, or 8.3 of run at up to 3 bits. No single row gives half of either.
- J1: 2 bits and 16. A third first-field-as-a-number would do it (23 bits); the escrow reads only two numbers.
- two-a: 3 bits at under 8. One lambda less would win there. Its three leftover lists still need theirs (e-left).

## Files
`parts.py`, `solve.py`, `run2.sh` (starts), `s-*.txt`, `t0.py` and `t0.txt` (reproduced programs, rows alone), `rows.py` and `rows.txt`, `check-*.txt`, `y.py`, `j.py`, `cross.py`. `s-now.txt` and `s-tagex.txt` are from before the fix: don't use them.
