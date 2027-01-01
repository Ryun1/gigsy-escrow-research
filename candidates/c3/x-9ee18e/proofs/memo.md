# Escrow: proofs by slots (agent proofs, session 9ee18e, 31 December 2026)

**Two finds. Best: `FIND-10174.src`, 10,173.78, 1,463 bits, 0 wrong of 14,046 (check.sh); verify.sh 8 of 8 as reported by the coordinator** (my own runs were duplicates and were stopped, so `verify.log` and `verify-10174.log` are empty). Live price 10,288.57, so 114.8 less.

**First: `FIND-10205.src`, 10,204.48, 1,463 bits, 0 wrong of 14,046 (check.sh).** 84.1 under the live price.
The coordinator reports verify.sh 8 of 8 on it, with the full check and a blind attack still running. I didn't see those outputs; my own verify.sh run was a duplicate and was stopped before it wrote a result.

## The idea
The path is chosen by the redeemer's **fields**. What the chosen path is then **given** is chosen by its **tag**:

    [(case fs AWARD REFUND) [(case tag #unMapData (\ _ bnd)) REDEEMERS]]

- AWARD ends in `#tailList`, so it needs a list. Only tag 0 gives one (the redeemers map).
- REFUND is `[O (\ s _ ..)]`, so it needs a record. Only tag 1 gives one (the start's bound).
- REDEEMERS is what the signature search hands back. It's an argument, so it's evaluated on both paths, and the poster's signature stays proved when tag 1 throws the value away.

Fields and tag that don't belong together give a wrong type, and a builtin refuses it. One `case` on the tag proves it for both paths. Three things go: the refund's `(case .. tag)`, its `\ _`, and its own mention of the bound. With the tag proved, the datum slot is `Constr kt ex`, which proves "nothing after the winner".

## Why FIND-10205 is exact (by hand)
Everything outside the last `case` is early-w's.

| Rule in ours.ak | What enforces it |
|---|---|
| only a spend with a datum | see "Other purposes" |
| the poster signed | `(case g [W [#equalsData cre]])`: the search fails at the end of the signers. Evaluated on both paths, as an argument |
| award: tag 0 | AWARD ends `[#tailList X]`; X is a list only for tag 0 |
| award: exactly one field | `(case fs (\ w ex ..) ..)` needs one; the payment's datum is built as `Constr kt ex`, and `kt` is 0 because it's also the payment's own tag. `Constr 0 [x]` is no output datum, so `ex` is empty |
| the winner is a key | the payment's tag is `kt`, an output's is always 0 |
| the winner isn't the poster | `(case [#equalsData cre key] #tailList)`: true has no branch |
| one redeemer | the map's tail must be empty: `(case tail error unit)` |
| the payment is exact | whole output compared: winner, our input's value, no datum, no script. `closed` is `[True]`, the same Data as `[None]`; the ledger always closes a lower bound, also an infinite one |
| what was locked | the inputs are searched for our own reference |
| refund: exactly `Constr 1 []` | no fields picks REFUND, which opens X as a record: tag 0 gives a list and fails, tag 2 and up has no branch |
| refund: a start, later than the deadline | the bound's first field is read with `#unIData`; `deadline < start` must be true, so equal is refused |

**Redeemers**
| | no field | one field | two or more |
|---|---|---|---|
| tag 0 | refused: `#unConstrData` on a list | the award | refused: `ex` isn't empty, `Constr 0 [..]` is never an output datum |
| tag 1 | the refund | refused: `#tailList` on Data | the same, also with a hash that an output holds, paid or not |
| tag 2 and up | refused: no branch | the same | the same, also with a datum that an output holds |
A redeemer that isn't a constructor fails at `#unConstrData`, here and in ours.ak.

**Other cases**
- Script winner: `kt` is 1, so the payment sought is `Constr 1 [..]`, which no output is. With an extra hash too.
- No start: the bound is `Constr 0 []`, `(case [] ..)` has no branch, refused. For an award it isn't opened, so an award passes with or without a start.
- An infinite start (`Constr 2 []`): the same refusal; the ledger doesn't make one.
- Two redeemers: an award is refused, a refund isn't affected, as in ours.ak.
- Our lock first or not among the inputs: no difference. The tag's proof doesn't use the input search (that was a1-miss's hole).

**Other purposes**
- Mint, withdrawal, vote: one field, so `(case opt ..)` gets an empty list and fails.
- Certificate, proposal: two fields, the first a number.
  - Award: our "own reference" is that number, equals no input's reference, and the search fails.
  - Refund: never looks at the own reference, so it rests on the datum. A proposal's first field is a number, not a record. A certificate's first field is a credential, `Constr k [hash]`, or bytes (pools). A credential has no second field, so the deadline's `#headList` fails; bytes fail earlier.

**Not sure of, or not checked**
- A datum that isn't `Constr 0 [key, number]` can differ from ours.ak; the brief allows that.
- The certificate and proposal argument uses the shapes in `inbox/c3-agent-brief.md` and my knowledge of the ledger, not a run.
- Budget on large batches: not run by me.
- I know of nothing it gets wrong.

## FIND-10174: the same, with the refund's test half applied
    [(case fs AWARD [#lessThanInteger DEADLINE]) [(case tag #unMapData (\ _ START)) REDEEMERS]]
Tag 1 now gives the start as a **number**, `[#unIData (case [#unConstrData bnd] (\ _ #headList))]`, and the refund is a comparison that waits for it. Same 1,463 bits, one call of the opener less on a refund.
**Exactness, where it differs from FIND-10205.** The signature, payment, winner's key, one redeemer, locked value and the other purposes' award side are the same text. The tables above describe FIND-10205's refund as opening a record; for this file read:

| Case | FIND-10174 |
|---|---|
| refund, `Constr 1 []` | `[#lessThanInteger DEADLINE START]`, true only if deadline < start. Equal gives false, and the last `case` has `error` for false |
| tag 0, no field | the comparison gets the redeemers map, a list, and fails |
| tag 1, one field or more, any extra (hash, datum) | START is a number, so the award's `#tailList` fails. With no start it fails when START is read |
| tag 2 and up | no branch, as before |
| no start, `Constr 0 []` | START's `(case [] ..)` has no branch: refused. Only read under tag 1, so an award isn't affected |
| infinite start, `Constr 2 []` | the same refusal; the ledger doesn't make one |
| signature on a refund | the search is still the argument of `(\ _ START)`, and arguments are evaluated first, so a missing poster fails |
| several redeemers on a refund | the redeemers aren't looked at, as in ours.ak |
| certificate, as a refund | opened as a datum, a credential has no second field, so DEADLINE's `#headList` fails |

## Matrix: proofs by slots
T = redeemer's tag, K = credential's tag, ex = nothing after the winner, tail = one redeemer, fs = no field in a refund's redeemer. Bits are against the 1,466-bit program, by hand count unless a file is named.
| Slot | T, award | T, refund | K | ex | tail | fs |
|---|---|---|---|---|---|---|
| Payment's own tag | 0 | - | 0 | - | - | - |
| Datum slot's tag | 0, but lets out tag 1 + hash and tag 2 + datum when ex shares the slot | - | 0, lets out a script + hash when ex shares it | - | - | - |
| Datum slot's fields | - | - | - | 0, whole only if the tag beside it is proved elsewhere | - | - |
| Ending | - | 12 + 6 (returned, `UNSAFE-1466`) | - | +6, with tail (`early-w`) | 0, `#tailList` | 12 + 6 (returned) |
| Own `case` | 18 | 23 | 18 | 23 | 23 | 23 |
| Drop count | 35 | 35 | 15 | - | - | - |
| `false` in the input test | +1, only if an input misses first (a1-miss) | - | +1, the same gap | - | - | - |
| Path chosen by it | 18 more, then fs is open (`UNSAFE-iii-fs`) | the same | kt-test, 1,514 bits | - | - | 0 |
| **What the path is given, chosen by it** | **-3 for both together (`FIND-10205`, `FIND-10174`)** | | | | | |
With the last row T is whole, so K takes both tags of the payment, ex the datum's fields, tail the ending and fs the choice of path. Every other slot costs nothing.

**Pairings that fail**, by hand: path by fields and ending by tag (one shared comparison) comes to 1,478 or 1,479 bits, but fields and tag are then never tied together. It lets out `Constr 0 []` as a refund, or `Constr 1 [winner, hash]`.
**kt-test's freed slot:** no use for it in this family. K's slot already costs nothing here, and choosing by K costs at least 19 bits.
**`(case tag red low)`** (merge's lead): this makes it needless, since the choice by fields and the choice by tag are 19 bits each and neither opens a record.
**d1, o1-trap, a1-miss:** FIND-10174 is under all three as they stand with their holes (10,187.91, 10,219.54, 10,250.24), so I built no repair of them.

## Measured
All with check.sh, 14,046 cases.
| File | Price | Bits | Wrong | What it is |
|---|---|---|---|---|
| **FIND-10174.src** (= n5.src) | 10,173.78 | 1,463 | 0 | the start as a number, refund half applied |
| n9.src | 10,194.55 | 1,462 | 0 | n5 with `(\ _ #headList)` named, 4 uses: 1 bit less, 20.8 dearer |
| FIND-10205.src (= n4.src) | 10,204.48 | 1,463 | 0 | the first find |
| n8.src | 10,214.32 | 1,468 | 0 | n5 with `#headList` named |
| n7.src | 10,217.32 | 1,470 | 0 | n5, deadline by `case` |
| r5.src | 10,268.08 | 1,467 | 0 | n9, purpose by the named helper |
| early-w.src | 10,309.93 | 1,472 | 0 | control |
| n6.src | 10,316.17 | 1,483 | 0 | whole refund test under the tag, the path hands it on |
| r2.src | 10,316.17 | 1,483 | 0 | deadline under the tag, start in the path |
| r4.src | 10,414.55 | 1,503 | 0 | tail taken under the tag |
| r1.src | 10,485.10 | 1,523 | 0 | range opened once, each path opens the bound |
| UNSAFE-1448-T.src | 10,155.37 | 1,448 | 32 | tag never proved for a refund, half for an award |
| UNSAFE-1466.src | 10,250.24 | 1,466 | 2 | the known program, bound opened by O. On disk already as r2-steps/UNSAFE-o1-trap.src, 30.7 cheaper. Lets out tag 1 with a hash, tag 2 with a datum |
| UNSAFE-iii-fs.src | 10,250.29 | 1,466 | 212 | path by tag: lets out a refund with fields |
| UNSAFE-r3.src | 10,312.70 | 1,481 | 212 | the same hole, on n5 |
`build.py`, `build2.py` and `build3.py` write them; the FIND files are copies.

## Where FIND-10174's bits are (measured)
Search 185, opener 79, signature 61, own value 182, payment with the key test 529 (own value and its search included), award 558 (payment included), refund 61, tag 1's branch 71.

## What would have to change
- 1,463 bits fill the byte exactly. The next step is **8 bits less for under 44 of run**; n9 needs 7 less for under 23.2.
- Start for the ordinary searches: n5.src and n9.src. Open parts: from the datum to the last `case` (bound, closed flag and signers' list), and the two unused leftovers after the datum, `nil _`, 8 bits of lambdas.

**Tried by count for 1,455 bits, none fits** (c05188's blocks and table included):
| Idea | Bits |
|---|---|
| last `case` with one branch, both paths ending in false (saves 5) | +20: "one redeemer" has to become a test of its own |
| datum's field list named whole, `(case PAIR (\ _ d K))` | loses: the poster's key is read twice, so it still needs a name |
| `Some datum` opened by hand, so its leftover needs no lambda | +40, or +33 with the helper named |
| the two leftovers after the datum used by an ending | none found: every list builtin accepts or refuses `[]` whatever the path |
| range opened once | +60 (built, r1) |
| purpose by the named helper | +5 on n9 (built, r5) |

## Not checked
The full check, the judge, a blind attack and any machine search on FIND-10174. The matrix is counted by hand, except where a file is named; no generator tried all pairings.
