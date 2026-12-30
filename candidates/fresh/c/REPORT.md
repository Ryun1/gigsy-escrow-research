# Designer c: shared helpers first

Best: `a7.src`, **11,395** (197 bytes, 1552 bits, 296.8 steps, refund 10,152). All verify checks pass.
Target of 11,000 not reached.

## Exact programs (measured; "verify" = price, fast 0 of 143,416 wrong, hostile redeemers, batches, large awards)
| file | price | bits | steps | tested | shape |
|---|---|---|---|---|---|
| a7 | 11,395 | 1552 | 296.8 | verify | F + L, outputs' search nested in the inputs' test |
| n1 | 11,483 | 1572 | 296.8 | verify | F + L, searches in a row; the inputs' search IS the value |
| h1 | 11,501 | 1560 | 305.8 | fast | a7 plus E = F twice |
| h2 | 11,579 | 1550 | 329.8 | verify | a7 with U (tag, fields), F built on U |
| h3 | 11,702 | 1576 | 321.8 | verify | a7 plus Q: first field, then the fields of the second |
| d1 | 11,852 | 1639 | 294.8 | verify | direct style: H as a case branch, no continuations |
| k1 | 13,594 | 1954 | 293.3 | verify | U + loop starter M, three written-out loops, no F, L or H |
| a1..a6b, p*, h0 | 11,395 to 12,394 | | | price (a1-a5, a6, a6b also fast) | steps on the way to a7, same shape |

## Helpers
- F g d = g (first field) (other fields). [F [F g]] goes two deep; the skipped tails wait as extra arguments.
- L p d = first item of Data list d that passes p; a hit returns `headList`, which eats whatever list waits next.
- H d _ = fields of d, used as `(case xs H)`. U g d = g tag fields. M w d = start the loop w on d.

## Ideas that paid (bits saved, my sums)
- Signers' hit takes the head of the rest of the transaction, which is the redeemers map: 43.
- The inputs' hit takes the head of the winner's hash list, so nothing sequences that search: 23.
- Award ends as bare `tailList`, refund as `(\ _ fields)`; both wait for the map: 16.
- `case` treats [] like true (second branch). So "leftover is empty" is both the check and the answer:
  leftover redeemer fields, the map's tail and the refund's empty fields need no test of their own: 6 or so.
- A test may answer `(constr 1 x)`: the shared hit branch receives x (used in n1).
- `lessThanEquals` with one branch instead of `lessThan` with error: 5.
- The credential's tag is the 0 of the expected output, so a script winner can't match.

## Organisations compared on paper (estimated bits, whole contract)
F only, loops written out 1665+; F+L 1550; H+L 1620; F+H+L 1620; U+F+L 1550 but 25 more steps; F+L+J (skip to
second) 1566; F+L taking a predicate and a continuation 1575; hit = nullList 1650; hit = tailList 1600;
index helper over the transaction list 1635; two-fields-at-once helper instead of F: can't be exact, a datum may have one field.

## Why the checks hold
- Redeemer tag: `case tag` has two branches; anything else fails. Award needs a first field, refund returns its fields, which must be [].
- Leftover fields in an award are the inputs' test's answer: if non-empty, the loop goes on, no other input has the reference, it fails.
- Expected output: constrData (credential tag) (winner : value : [NoDatum, None]). The last two are a constant, so the
  datum-hash trap has nothing to stand in for.

## Learned
- Everything before the constant K is rounded up to a whole byte: a7 sits right at the edge there (1 bit of padding), so
  savings before K count only in eights. One bit saved after K (refund, map, F or L) is worth 44.
- Steps hardly move (293 to 306 in the four main shapes): a field step is about 12 steps, a search about 19. Bits decide.
- F's 11 uses and L's 3, with their definitions, are about 500 bits, a third of the contract. A better idea has to go there.
UNSAFE-t*.src are size probes, not programs.
