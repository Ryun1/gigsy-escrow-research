# Sums of small exchanges on d6b and two-a (session c05188, e-three, 31 December 2026)

**No find.** No sum of up to four of the exchanges below gets under a start. Nearest: d6b with the map's tail taken by case, 10,185.1 (3.1 dearer than d6b); two-a with `[#constrData kt]` named, 10,213.2 (3.5 dearer than two-a).
Starts: `e-pairs/d6b` 10,182.00, 1,460 bits, run 2,042.0 (needs 9.0 less run at up to 3 more bits, or 5 bits less at up to 35.0 more run); `e-tag/two-a` 10,209.74, 1,458 bits, 2,069.7 (3 bits less at up to 7.2 more).
Measured = price.py on both scored paths. No new right program was made, so nothing went to verify.sh or the full check. "Counted" = by the bit formula or by hand.

## 1. Exchanges, each alone (measured, `t2.py`, `t3.py`, `t4.py`)
| On | Exchange | Bits | Award / refund | Average |
|---|---|---|---|---|
| d6b | `(\ _ #headList)` named, four uses | -1 | | +20.8 |
| d6b | `(\ d _ [#unIData d])` named, start and deadline (e-pairs' d6i) | -3 | | +51.5 |
| d6b | start as first field by O | 0 | 0 / +61.4 | +30.7 |
| d6b | #unMapData and the case in place of #tailList: `(case MAP (case tag (\ _ t t) (\ _ _ dl)))` | +11 | -0.8 / +6.9 | +3.1 |
| d6b | the same, each tag to its own end | +14 | -0.8 / +7.8 | +3.5 |
| d6b | map opened only under tag 0 | +20 | +20.8 / -17.5 | +1.7 |
| d6b | each tag ends by itself, deadline by #headList | +23 | +20.8 / -16.6 | +2.1 |
| d6b | list turned into a value by #chooseList | +35 | +98.8 / +67.7 | +83.3 |
| d6b | number taken inside the refund's comparison | +20 | 0 / +20.8 | +10.4 |
| d6b | knot of W tied once at the let, list wrapped again by #listData | +29 | -83.1 / 0 | -41.5 |
| d6b | outputs by #headList of #tailList; value by a second case | +13; +27 | | +10.8; +9.9 |
| two-a | `(\ _ #headList)` named, three uses | +6 | | +20.8 |
| two-a | `(\ d _ [#unIData d])` named | +4 | | +51.0 |
| two-a | `[#equalsData cre]` named; `[#constrData kt]` named | +5; +5 | +6.9 / +20.8; +6.9 / 0 | +13.8; +3.5 |
| two-a | deadline by case; start by O | +7; 0 | 0 / -0.9; 0 / +61.4 | -0.5; +30.7 |
| two-a | the half-applied #chooseList made outside, `[O m w]` | 0 | 0 / +52.1 | +26.0 |
| d-datum-inside | redeemer opened later; each tag to its end; tail by case | 0; +23; +11 | | 0; +2.1; +3.1 |
The knot at the let is the only row that saves real run. 41.5 of run is worth 7.5 bits, and it costs 29.

## 2. Sums (`sums.py`, `sums.txt`)
All sums of up to four rows whose places don't touch, with e-rows' and e-pairs' rows added: 3,074 on d6b, 1,628 on two-a. It adds; it doesn't build. e-rows found that such sums were right to 0.00 there.
The rows with fewer bits (named -1, -3, -4, first field -1, #sndPair -3) mostly touch the same two places, the winner's address and the start. Those that don't overlap cost more run than the byte gives.

## 3. One helper or two, over all spellings (`share.py`, `parts.py`, `share.txt`, `share-small.txt`)
Each of 14 parts gets every spelling up to 25 bits dearer that a set of equal rewrites makes from the hand-written ones, at most 60 a part. For every pattern two of them have in common, with 0 to 3 parameters (about 1,200 patterns), it takes for each part the spelling that's shortest with it. So it finds a helper that only pays once two parts are rewritten for it.
**Control:** by itself it finds the known -4, -3, -1, +5 and +8, and no others below +12 but the +4 on two-a. That's all there is:
| Helper | d6b, d-datum-inside | two-a (two-b the same but for the third) |
|---|---|---|
| first field through O, `[O (\ a b a)]` | -4 | - |
| `(\ d _ [#unIData d])` | -3 | +4 |
| `(\ _ #headList)` (run on d6b and two-a only) | -1 | +6 |
| `[#constrData kt]` | +5 | +5 |
| `[#equalsData cre]` | - | +5 |
| two openings, `(\ k [O [O k]])` | +8 | +8 |
| the best two together | +1 | +9 |

## 4. By count: why the second value of d6b is near its floor
It must hold tag, dl, cre (16 each), #unMapData and #unIData (15 each) and the signature. The joins cost 45: #tailList 19, `\ _` 4, `\ d _` and d 24, two choices -2. A win needs 40. The other ways to join them that I counted cost 48 (tail by case under the tag, d6a), 56 (#unMapData's list opened by case) and 73 or more (#chooseList).
A fifth use of `(\ _ #headList)` on d6b wins if it costs at most 3 bits. The nearest is the purpose, at +5 (e-rows' count).

## 5. A slip to avoid
- `[O (\ _ #headList) x]` is the **second** field, `(case [#unConstrData x] (\ _ #headList))` the **first**. Sharing them looks like 28 bits less (`UNSAFE-first-is-second.src`, 1,432 bits) and refuses the scored award.
- `UNSAFE-refund-unsigned.src`, 10,030.29, 1,456 bits: signature only under tag 0. Lets out 391 of 17,418. It shows that the refund's signature and map cost 4 bits and 151.7 of averaged run in d6b, so the bits of the signature are already paid by the award.

## 6. Machine
moves.sh (several steps deep, width 90, 55 s, through slot.sh) on two-a: 964,928 made, 13,655 priced, 421 right, 10,209.7 stays (`m-two-a.txt`). It stopped at its time limit, on a loaded Mac.
Its runs on two-b, two-t and d6b-n were taken out of the queue before they gave a result. e-pairs ran it on d6b: nothing.

## What would have to change
- d6b: one lambda less together with the named `(\ _ #headList)` (1,455 bits, about +14). e-left closed the throwaway ones.
- Or two steps less on both paths at up to 3 bits more. The only calls made often enough are O's and W's; every faster form of either costs 29 bits or loses our own reference.

## Not checked
- moves.sh on two-b, two-t, d6b-n and d-datum-inside.
- Rewrites that aren't in `share.py`'s set or in the tables; three helpers at once; rows that only work together.
- The empty fields: dropped on the coordinator's word (that program is 1,461 bits).
