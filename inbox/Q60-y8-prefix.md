# Q60 (y8), part 2: the access prefix and the winner fragment of c3 (11,038), by machine

**Result: c3's prefix is the cheapest there is in the space searched, both in bits and in price. Its winner test and award ending are least too.**
No new best. Nothing here is under 11,038, so no `--full` or judge run.

## Prefix (`candidates/y8/plan.rs`; `plan HELPERS SLACK MAXSOL TIME`)
Uniform-cost search over states (named values, waiting arguments) from the raw context to the point where the signer search starts. A move is:
name or drop the first waiting argument; open it with a helper; `case` on any list expression; `case [#unConstrData ..]` on any record expression; push an
expression as an argument. Expressions are built from the names with headList, tailList, dropList n, `case L (\ _ #headList / #tailList)`, and the same on a record's fields.
At the end each use pays its cheapest expression: ins, outputs, own, poster twice, deadline, redeemer, signers-onwards, and the range, its lower
bound or the bound's time as the value `[BODY X]` (the refund's openers get cheaper by 20 or 40 bits). The range may also stay a waiting argument, with the final case outside.
A lower bound prunes the search; it is checked against the cost of the solutions printed (this caught one mistake in it).

| Helpers besides `open` | Best total (definitions, prefix and glue) | Note |
|---|---|---|
| none | **492 bits**, three ways | c3's; opening the range early and passing the bound; or passing its time |
| `(\ _ #headList)` named | 498 | |
| `first` | over 498 | |
| second field; tag and fields; `\ k l. case l k`; open a list's head record | over 498 each | |
| `\ k. [open [open k]]` | over 492 | built: 8 bits dearer (`q4`) |
| the double opener with each of three others, `first` with second | over 492 | |
- With run time counted, c3's prefix is the only optimum: 623.4 in bit units, and the next ending is 12 units, about 66 lovelace, dearer.
- The two ties cost more run time: `q2-ft.src` has c3's 1511 bits and 11,226; `q1-lb.src` 11,176 (4 bits lost to padding).

## Openers (`syn4.rs`, narrowing with unConstrData, headList, tailList, dropList and the integers 0 and 1)
| Hands over | Least bits | Term |
|---|---|---|
| head and tail | 79 (complete to 80) | today's, or `(case (case U (\ _ f f)) k)` |
| head and tail, right for tag 0 only | 74 | `(case (case [#unConstrData x] #dropList) k)`; loses `own`, since a spend's tag is 1 |
| tag and fields / fields | 53 / 57 | |
| returns first field / returns fields | 56 / 57 | |

## Winner and award ending (same tool, with `open` as real code)
P is the payment search: P 0 gives `#headList`, P 1 fails; it is written out, so it may appear once.
| Fragment | Least bits | Searched |
|---|---|---|
| w to key, tag proved 0 through P | 85, four ways | complete to 88 |
| the same when P doesn't check the tag (c2) | 104, six ways | complete to 104 |
| with the poster comparison | 116, eleven ways | complete to 116 |
| ending: one field, one map entry, test false (`#chooseList`) | 75, one way | complete to 75; other orders of waiting arguments, or a final `case R unit`, none to 80 or 85 |
| second field of a record / second of a list | 51 / 37 | complete |
- If P were a name, `(case [#unConstrData (case [#unConstrData w] P)] P)` is 78: any function taking 0 to `#headList` also reads a first field. Naming P costs more.
- The payment itself was not searched, only its tag, the money's last step and the lock's test (part 1).

## Whole programs (`build2.py`). q2, q3, q4 and q6 pass the quick check (exact on everything the chain can produce); q1 and q7 are priced only
| File | Change to c3 | Award | Bits | Steps |
|---|---|---|---|---|
| q6-wopen-c3 / q7-wopen-c2 | `case fields [open (\ c _ ..)]`, winner read as `[#headList fields]` | 11,108 / 11,116 | 1511 / 1509 | 291.8 |
| q4-open2 | double opener named | 11,145 | 1519 | 290.8 |
| q1-lb / q2-ft | range opened early | 11,176 / 11,226 | 1515 / 1511 | 294.8 / 307.8 |
| q3-ft-none | q2, with `[NoDatum, None]` as `mkCons (constrData kt nil) closed` | 11,193 | 1490 | 314.8 |

## For crossing
- **A free nil:** the third argument after `own opt` is always `[]`, already bound as `_`. So NoDatum is `[#constrData kt nil]`, 43 bits, without the redeemer's leftover fields.
- With the lower bound open, that and `closed` replace the constant and save 21 bits (q2 to q3), but the two extra openings cost more. It pays only where the bound is opened anyway.

## Not covered
Values taken from the redeemers map or from a search's hit, openers with their own knot, constr in openers, signers searched before the redeemer is reached,
award and refund using different prefixes. So this is a bound for this layout, not for every program.
