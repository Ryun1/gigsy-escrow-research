# Q123, time lock by hand (30 December 2026)

Best: `best-4996.src`, 4,996 (was 5,168): 90 bytes, 699 bits, 119 steps, 12,522 mem, 4,342,927 cpu.
To save the next byte it needs 4 bits (5 are printed as spare, and one is always used as padding).

## Where the money goes
Bits x 5.5, plus steps x 6.93. Both scored transactions run the same steps: one signer, and the end of the range is never opened. Steps from `profile.py`, which checks that its marked copy is the same program; bits from `parts.py`.

| Part | Bits | Steps | Bits + steps, lovelace | What for |
|---|---|---|---|---|
| version, outer lambda, helper's binding | 36 | 3 | 219 | |
| helper g: open the second element of a list, or the first field of an opened record | 56 | 36 | 557 | five calls of 7 steps |
| open the context | 62 | 9 | 403 | transaction, and the rest |
| purpose, option, datum | 101 | 14 | 653 | three calls of g |
| transaction fields from 7 on | 74 | 9 | 469 | range, then signers |
| start as an integer | 99 | 13 | 635 | two calls of g |
| opens as an integer | 46 | 6 | 295 | |
| comparison and its case | 25 | 4 | 165 | |
| signers taken out | 40 | 6 | 262 | |
| start of the search | 42 | 6 | 273 | |
| the search | 118 | 10 | 718 | one round |

That adds up to 116 steps; the other 3 are for handing over the context. The builtins' own running is extra, about 210, a third to a half of it the one equalsData.

## What won
1. **The tail flows into the next function (20 bits, 4 steps).** `case` on a list applies its branch to head and tail. The branch may take the head only and end in a function, which then gets the tail. So `(case FIELDS (\ range (case [#lessThanInteger start opens] #headList)))` checks the time and gives the signers, and the tail never gets a name. It was `(\ range rest (case .. [.. [#headList rest] ..]))`.
2. **The datum through `(case D #dropList)`** (its tag is 0): 5 bits less than `(\ _ l l)`. The searches had this one.
3. **The search is `case`'s own branch** (2 bits, 3 steps): `(\ x r s (case TEST [(case r s) s] unit))`, started by `[(case SIGNERS s) s]`. A find on owner. Self first, `(case r [s s])`, prices the same (`selffirst.src`).

## Layouts
"loop" is the third point above.

| File | Price | With the loop | Idea, and why it won or lost |
|---|---|---|---|
| a1 | 5,017 | **4,996** (a1-selflast = best-4996) | datum outside, time check on the way to the signers |
| b1 | 5,017 | 4,996 (b1-selflast) | the other way round: the range outside, and the search's hit is `#headList`, which takes `opens` from the datum's tail. Exact tie: each order leaves one tail that needs a name |
| a2 | 5,025 | 5,004 (a2-selflast, 693 bits) | opens the context twice instead of naming its parts: 6 bits less, 6 steps more |
| o1 | 5,072 | 5,052 (698 bits) | names the opened context: 1 bit less, 7 steps more |
| k1 | 5,188 | 5,167 | helper from a record to its first field: start costs 24 bits less, the way to the datum about 57 more |
| n1 | 5,260 | 5,239 | no helper: 17 steps less, 65 bits more |
| f1 | 5,435 | not tried | helper from a list to the opened fields of its first record, dropping by the tag. The kind's tag is 1, so its time gets dropped, and that step has to be written out |
| h1 | 263,351 | not tried | time check by dropping `opens - start` fields. Right, but dropList is charged for the size of a negative number too |

All of them answer like the organiser's contract in `odd.py`. Only the ones named under Checks went through any.sh.

## Fields and structures
- **The range is the only place with the time.** Redeemers can say anything, so no hint from there.
- **Way down:** transaction, 7, lower, kind, time. Four of the five openings are first fields; the way to the datum goes second, second, first. g does both because `(\ _ #headList)` gives the first field of an opened record and the second element of a list.
- **Fields 7 and 8** share one dropList. Dropping 6 would let g open the range, but then the signers are two further on, and that costs more.
- **`(case [#lessThanInteger start opens] X)`**: 6 bits and a step for the refusal. Nothing I found uses the answer for less.
- **Without taking the times out:** Data has no order. serialiseData costs 193 to run, and its bytes don't sort for negative numbers or different lengths. Value builtins would need a map built. Two unIData are 30 bits, and nothing came near.
- **Start and opens as `[time]` and `[opens]`:** one function for both costs more than it saves, with only two uses.
- **The owner:** equalsData on whole Data, about 75 to 105 to run. equalsByteString would save most of that but needs two unBData, 30 bits.
- **Signers:** no builtin looks for a member of a list, so it has to be a loop.
- **No start** is Constr 0 [], so headList fails on []. A lower bound of Constr 2 [] can't happen on the ledger, and fails the same way.
- **`closed`:** the ledger always writes True for a lower bound: a transaction's start slot is the first one in which it's valid. The organiser's contract doesn't read the flag either, so ignoring it can't make a difference.

## Exactness
| Check in ours.ak | What does it here |
|---|---|
| spending, with a datum | g on [redeemer, info] opens the info; `(\ _ g)` opens its second field; g opens the first field of that; two fields are read from it |
| start is finite | headList of the kind's fields |
| start >= opens | lessThanInteger is false, or there is no branch |
| the owner signed | the search; an empty list has no branch |

Everything is strict, so all of it runs before unit.
- **Mint, withdrawal, vote:** the info has one field, so its second doesn't exist.
- **Certificate:** the second field is the certificate. Its first field is a credential with one field, or bytes for a pool. The credential's tag drops 0 or 1 of its one field, so there's no second for `opens`. Bytes can't be opened as a record.
- **Proposal:** the first field of the second field is the deposit, a number.
- **Spend without a datum:** None has no fields.
- The datum's own tag isn't checked to be 0; another tag isn't the described shape.
- Redeemer: never read. Other locks, reference scripts, staking parts, outputs: never read, and the organiser's doesn't either.
- **Budget:** with 198 signers and the owner last: 268,819 mem and 265,245,787 cpu; theirs 645,137 and 187,766,791. More cpu a signer than theirs, less than half the memory. Theirs reaches 16.5M mem while ours is at about 7G cpu of 10G at most, so by this estimate no batch of locks fits theirs and not ours. Worked out from the cost per signer, not run as a batch.

## Checks
- any.sh, exit 0: a1, b1, a2 (with the old loop).
- keep.sh on best-4996 (any.sh inside): passed, kept as `candidates/c3/time-lock/best-4996.src`. b1-selflast, a2-selflast, selffirst, k1, n1, f1, h1, o1 and p1 to p4 have not been through any.sh.
- `odd.py`, 2,162 cases against ours.hex, no difference for a1, b1, a2 (both loops), k1, n1, f1, h1, o1 (old loop): start and opens from 0, 1, -1, 5, -5, around 2^63 and 2^64, 10^40 and -10^40, no start, an end or none, 0 to 4 signers, redeemers copied from the transaction, no datum, 130 and 198 signers with the owner first, in the middle, last and missing.

## Worth a search
`best-4996.src` (needs 4 bits), `b1-selflast.src` (same, another order), `a2-selflast.src` (693 bits, needs 6), `selffirst.src`, `o1-selflast.src` (698).

## Swap's opener (added after the hand-in)
`o` = `(\ k x (case (case [#unConstrData x] #dropList) k))` opens a record and gives its first field and the rest to k. Six openings use it here: context, info, option, datum, range, lower bound. It also saves the outer lambda, since `[o K]` is already a function waiting for the context. Built by `o.py`; 0 of 10,002 wrong in moves.sh --check for each, and no difference in `odd.py`. Not through any.sh, as none is under 4,996.

| File | Price | Bits | Steps | |
|---|---|---|---|---|
| p3 | 5,029 | 687 | 136 | the transaction is named and opened on its own |
| p1 | 5,100 | 686 | 145 | `[o [o K]]` opens context and transaction in one go; info reached by tailList |
| p2 | 5,100 | 686 | 145 | the same, info taken out as a value |
| p4 | 5,244 | 697 | 163 | an opener that keeps every field whatever the tag: the kind can use it, the info can't |

It loses because p3 saves 12 bits over best-4996 (2 bytes, 88) but takes 17 more steps (about 121 with the builtins). The reasons:
- The helper g already does five openings at 16 bits each, with 56 bits of definition against 74.
- The kind has tag 1, so its time has to be taken out by hand: 52 bits.
- The info isn't the first cell of what's left after the transaction, so reaching it costs 37 bits.
- Every opening leaves its rest behind on the way: four parameters that are never used, 16 bits.
p3 needs 8 bits less at no extra step to win (4,985), or 5 steps less at the same size. I found neither by hand.
p5.src is a leftover that refuses everything (it has the first, wrong way to the info): ignore it.
