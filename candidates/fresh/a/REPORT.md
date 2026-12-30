# Designer a: report

All prices are measured with tool.sh. "Fast" = 0 wrong on the fast set; "verify" = every check in tool.sh verify.
The "full and judge" run that verify mentions was not run (it isn't one of the three allowed commands).

| file | price | bits | steps | tests | shape |
|---|---|---|---|---|---|
| d8 | 11,430 | 1539 (195 B) | 300.8 | verify | d7 + H = [U (\ h _ h)], a first-field helper derived from U |
| d7 | 11,461 | 1551 (196 B) | 297.8 | verify | a search returns the argument waiting after it |
| d6, d5, d4 | 11,649 / 11,846 / 11,948 | 1582 / 1605 / 1620 | 301 / 305 / 307 | fast | steps towards d7 |
| e1 | 11,777 | 1559 | 339.3 | verify | second opener V: f gets field 0, field 1, rest |
| z1 | 12,108 | 1668 | 290.3 | verify | opener returns the field list, everything else by case |
| d3 | 12,134 | 1600 | 340.8 | verify | a search's hit is #nullList; range opened once for both paths |
| y1 | 12,173 | 1683 | 292.7 | verify | tail style: own input loop, nothing returned |
| d2 | 12,294 | 1632 | 342.8 | fast | output search nested in the input test, hits return true |
| d1 | 12,443 | 1671 | 357.8 | verify | searches return the found item, straight sequence |
| x1 | 13,029 | 1766 | 331.0 | verify | an award never opens the redeemer |

## How d8 works
- U f d opens a constr and feeds head and tail to f. F q l k searches Data list l with test q and returns k.
- `case` takes a list as a truth value: [] picks the second branch like true, a cons picks the first like false.
  So F's waiting argument k is a free emptiness check.
- Signers: (case ss [F [eq creator]]) returns the rest of the tx fields, redeemers first.
- Output search runs inside the input test. It waits on the redeemers map's tail u and returns it: u = [] is a hit.
- The outer search waits on the redeemer's leftover fields and returns them to the last (case X error unit).
- Payment = constrData r (winner : value : [NoDatum, NoScript]). Equality with a real output proves r = 0.
- Winner's key: head of (case [unConstrData cred] #dropList) = dropList tag fields. A script tag 1 empties the list.
- Refund: (case [start <= deadline] r): true has no branch, and the result r must pick branch 1 of the last case.

## Why each check holds
r = 0: output tags are 0. Leftover redeemer fields: last case. Refund's fields: the dispatch is on them being empty.
Key tag: dropList. Not the poster: one-branch case. One entry: u. Own input: whole reference. No datum/no script: constant.

## Sums (estimated from the cost table; raw bits, no padding)
U 84, H 44, F 194; ctx/purpose/datum opening 182; tx fields and signers ~145; dispatch 60; winner check ~115;
input test 85; value 77; one entry ~63; payment ~235; refund ~175; last case 21.

## Estimated and dropped
- Inline input loop instead of F: +85 bits, about -14 steps. Separate loops with a shared self-applier: over +100 bits.
- One opener that always hands over two fields: about +80 bits (option, datum and bound have or may have one field).
- Continuation passed to the search with the found item: +60 bits or more.
- [NoDatum, NoScript] from the range's closed flag: ~5 bits either way, but ~26 more steps on an award.
- Checking the winner's tag by its place in the payment: ties with (case t ..); dropList beats both by ~20 bits.

## Learned
- `case pair builtin`: (case [unConstrData x] #dropList) checks tag 0 and gives the fields, with no names.
- Lists as truth values removed two emptiness checks and most of the glue.
- A helper made by partly applying another helper costs ~44 bits, so it pays after three or four uses.
- d8 has 1535 raw bits and 4 of padding. One bit of padding would reach 194 bytes (est. 11,386); I found no neutral 3-bit shift.
- Files UNSAFE-pad*.src are padding probes only.
