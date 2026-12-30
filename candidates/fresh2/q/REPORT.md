# Designer q: no shared search

Order of work: I built the plain unbanned program (c1) first, by mistake against the brief's order, then the
unbanned line o1..o7, then the two banned programs. All counts below are measured unless marked (est).
Every `.src` here gave 0 wrong on `fast` except o7a, which I only priced (143,416 transactions; the 30,161 set for
programs using sndPair). `verify` was run on o7, b1, b2 and c1. "Exact" beyond the tests is my own argument, at the end. `bal.py` and `t.sh` only close brackets and call tool.sh.

## Programs
| file | ban | price | bytes | bits | steps | level |
|---|---|---|---|---|---|---|
| o7 | lifted | 11,250 | 194 | 1532 | 294.8 | verify, all ok |
| b1 | kept (see note) | 11,660 | 205 | 1618 | 284.2 | verify, all ok |
| b2 | kept | 12,262 | 215 | 1700 | 305.8 | verify, all ok |
| w1 | lifted | 12,508 | 212 | 1677 | 330.2 | fast |
| c1 | lifted, first | 12,516 | 217 | 1717 | 305.8 | verify, all ok |
Steps on the way to o7: o1 12,124; o2 11,884; o3 11,716; o4 11,570; o5 11,410; o6 11,402. o3s = o3 with sndPair, +103.
o7a and o8 are o7 with other padding: 11,294 and 11,302.

## Organisations
- b1: signers and outputs use one key lookup; the inputs have their own loop, written around the award. The loop's
  first hit IS the rest of the award (tail position), so there is no found/not-found value.
  Note: a lookup is still shared by two of the three lists. b2 is the strict reading of the ban.
- b2: one loop, started once, on the signers. The whole contract runs inside its first hit and restarts the same
  loop through its own self-argument on inputs, then outputs. Costs 82 bits more than b1.
- o7: opener O (open a Constr, feed first field and rest to k) and search H (test, list). Award nested in the
  input test. c1 is the same nesting with a "field n" search and no opener.
- w1: search takes (key, projector, field number), returns what follows the hit.
Sums only (est, not built): loop combinator taking whole step functions +103 bits on o7; own field number search with
opener +24; list-fed opener 0 bits but about 10 steps more; opener that drops by tag -13 +114; pair loop over
(inputs, outputs) not costed fully.

## What saved bits, in order of size
1. O feeds (first, rest), and the tails left over wait as arguments: [O [O K]] costs 16 bits a level.
2. A hit returns headList. Signers fed by `case` as (signers, next fields) then give the redeemers map (-36).
   The input search's hit is the headList that takes the winner's hash out of its credential (-25 with item 3's first form).
3. `case` on a list: empty picks branch 1, like true. So `rest` (must be empty) is the input test's own "found", the
   redeemers' tail is the award's result, and the refund's tag r is the refund's result. One `(case X error unit)`
   checks all three (-27).
4. The program is `[O [O K]]`, a partial application waiting for the context: no outer lambda (-20 bits, -3 steps).
5. `(case [unConstrData cred] #dropList)` = fields after dropping `tag` of them: a script credential gives an empty
   list, so taking the hash also proves the tag (about -5, est).
6. `(case [unMapData m] (\ _ z ..))` binds the redeemers' tail directly (-12).

## Why o7 is exact
Tag 0: r is the tag of the expected output, and every output is Constr 0. One field: `rest` non-empty picks the miss
branch, and no later input has our reference (references are unique), so it fails. One redeemer: non-empty z picks
`error`. Refund: r=1 picks unit, 0 error, above 1 no branch. The map is never empty while we run.

## Near miss
193 bytes needs 3 more bits (o6-type with `headList rf`: 1530 without padding, padding can be made 1). I found none.
11,000 is about 45 bits away (est). No inexact file was kept: every idea I tried was either exact or dearer.
