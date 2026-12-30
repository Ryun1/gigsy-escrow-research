# Q63: fewer steps (r2-steps)

**Result: 11,000 not reached, and nothing cheaper of my own.** The best exact file is another session's `snap5`: **11,038**, 191 bytes, 1,511 bits, 282 steps,
copied to `candidates/r2-steps/best.src`. My only new exact file under the starting price, `n2.src` (11,124, 193 bytes, 1,525 bits, 281 steps, quick check only), was overtaken by it.
No `ar measure` run was made.

## Where the steps go
Average of the 12 priced awards, from `prof.py FILE.src`. A step costs 6.92, the same as 1.26 bits, so a change that saves steps must cost under 1.26 bits for each.

| Part | snap4 | snap5 |
|---|---|---|
| `open`, about 10 a call, 9.5 or 7.5 calls | 95.5 | 75.5 |
| `search`, 19 a call, 3 calls, and 11 for each miss (0.67 on average) | 65.3 | 65.3 |
| Main program | 145 | 134 |
| Binding the helpers, and starting | 7 | 7 |
| Total | 312.8 | 281.8 |

Main program of snap5 (outside the two helpers' own bodies):

| Job | Steps |
|---|---|
| Reach the poster: transaction, redeemer, spend info, datum | 28 |
| Input search: its call and its test (1.5 inputs) | 20 |
| Build the expected payment around the value | 16 |
| Winner's address to credential tag and key | 11 |
| Redeemer: open, choose the branch, take the winner | 12 |
| Payment search call, with the outputs list | 10 |
| Signature search call and the redeemers map | 10 |
| Key against poster, and `chooseList` | 8 |
| `dropList 6` | 7 |
| Value out of the lock | 6 |
| Names for range and the rest, range waiting, last `case` | 6 |

One `open` in full: name x 1, case 1, `unConstrData x` 3, two lambdas 2, `case fs k` 3. One `search`: name raw 1, `case` and `unListData` 4, set up the loop 8, test call 4, `headList` 2.
Builtins in snap4 cost 686, of which `equalsData` 542: signature 80, own input 98 for each input, key against poster 80, payment about 200.

## What didn't pay (bits, then steps; hand counts unless a file is named)
| Change | Bits | Steps |
|---|---|---|
| Open a record in place instead of calling `open` | +27 to +31 a place | -5 to -6 |
| Set up the search loop once, at the start | +28 | about -4 |
| Loop bound apart, called on an unwrapped list | +62 | about -16 |
| Loop with itself as last argument, `[(case t s) s]` (`a1`, `a2`, `a4`) | 0 | 0 |
| Name `#headList` once | +5 to +8 | -2 |
| Name `(\ _ #headList)` once (`v1`, `v2`: 11,154, 11,145) | -1 | +3 |
| `first` for the credential and the start time (`v3`, `v4`: 11,171, 11,207) | -4 | +13 |
| Named "open twice" | +8 | +3 a use |
| Constant typed as a list of Data, no `unListData` | +13 | -2 |
| Helper that goes from a list to the fields of its head | well over +100 in total | |
| Input test hands back the value itself | +11 | 0 or +1 |

## The range on the award path
Borrowing `[None]` from the lower bound costs an award two `open`s, about 25 steps with names, or 33 bits. Every other source I counted costs more bits than that:
`[None]` alone as a constant, the pair built from tags with a literal 1 (+61 bits in s1's shape), and the full constant with `extra` checked by a `case` (about +45, `n2`).
snap5 gets the full constant for less because `chooseList` checks `extra` and the map's tail together, and only the refund opens the range.

`snap6-built` (11,091, 1,472 bits, 312.8 steps) goes back to borrowing it and saves 39 bits for 31 steps, which is an even trade; I found no cheaper `[None]` for it.
c10's way of checking the credential (`dropList` by its tag) makes snap6 15 bits longer (`p1.src`, 11,158, price only).

## Comparisons (`eqs.py FILE.src` prints each one)
An average award in snap5 spends 542 on `equalsData`: signer 80.5, own reference 98.3 a call and 1.5 calls, payment about 200 a call and 1.17 calls, poster against key 80.5.
A call costs about 65 plus 2 for each unit of size, so making the arguments smaller saves little: a transaction id alone would save about 18 a call and isn't exact.
I found no exact way to drop one. All by reasoning, nothing built:
- Own input: other inputs can sit at the same script address without a redeemer, or carry a datum, so only the reference identifies it.
- Winner isn't the poster: it is an inequality and the other three are equalities, so it can't be folded into one of them. The winner may also sign, so the signer list doesn't show it.
- Payment: every part has to be checked, and splitting it adds a base cost for each piece.

## A `constr` with several fields
`(case (constr 0 a b c) f)` for `[f a b c]` costs 10 bits more and saves 1 step; with four arguments, 7 bits for 2 steps. It pays from about six arguments, and no call here has that many.
Extra fields on the existing `(constr 1 res)` are nearly free, but `#headList` takes only one argument and returns Data, so nothing can receive them. Hand count, nothing built.

## Optimiser
- Random search on snap4, s1, s2, n2, then snap5, c10 and snap6: several runs of 2 to 10 minutes, nothing below its starting programs.
- Every-position search on snap5, c10 and snap6 (`opt3/exh.out`): one part at a time replaced by a small term, all positions finished. Only equal-price swaps came out.
  It covers one change at a time and never builds a `constr` with several fields.
- An early run reported 11,023 (`UNSAFE-o1-trap.src`), which is **wrong**: credential tag on the payment, redeemer tag and `extra` in NoDatum, so `Constr 1 [w, hash]`
  or `Constr 2 [w, datum]` pays an output with a datum. Its test set lacked that case; the last two searches (`opt3`) used a set that has it.

## Two-change search (29 December)
**Nothing under 11,038.** Tool: `candidates/r2-steps/opt4` (`t3/release/superopt nb SEEDS THREADS CUT TAG`), starting points in `opt4/s`, results in `opt4/r.out`, not searched in `opt4/later` and `opt4/later2`.

### What one pass tries, and its size limit
At every part of the program, one at a time:
- any variable in scope, 16 builtins (headList, tailList, unConstrData, unListData, unIData, equalsData, dropList, lessThanEqualsInteger, constrData, mkCons, ifThenElse,
  chooseList, unMapData, lessThanEqualsByteString, lessThanByteString, serialiseData), `unit`, `true`, `false`, 0, 1, `error`; also those under 1 to 3 lambdas;
- `[f a]`, `[f a b]`, `[f [g a]]`, `(case x b)` with a small lambda as b, `(case x b c)` with single items; `constr` 0 or 1 with up to two fields;
- any other part of the same program that fits;
- edits of the part itself: drop it, wrap it, swap arguments, reorder up to three lambdas, add, replace or remove a branch or argument.

Terms with two applications, or a `case` on a variable with two chosen branches, are tried only where the replaced part is under 56 bits (200 bits in the "wide" runs); larger parts get the rest. A part may grow by about 29 bits.
Not built: three applications deep, a new `let`, other constants, `constr` with three fields, and most other builtins (`addInteger` and `unBData`, for example).
Before 01:50 UTC the tool had tighter limits and no `[f a b]`. The table says which runs used it.

### Planted tests
| Test | Result |
|---|---|
| 9 single plants in snap5: `search` 2, refund 2, payment 3, branch choice 1, input test 1 | all back to 11,038 and 1,511 bits |
| 4 pairs of plants, two passes | all back to 11,038 |
| `y0/mix/plant` p3 (range named, c10) | **no**: 11,397 only got to 11,396 |
| `y0/mix/plant` p5 (nil trick, s1) | **no**: stayed at 11,133 |

P1 to P7 and the pairs ran before `[f a b]` was added; P2, P8 and P9 ran with it. So an empty result here covers one or two small separate changes. It says nothing about moves that change several places at once.

### Searched
| Starting points | Tool | Outcome |
|---|---|---|
| snap5 and `y2/fields-then-tag`, wide | final | nothing cheaper |
| every other exact starting point I had within 20 lovelace (c10, b3 and h-c10-late, their equal-price forms, X8's, `both-tags-1510`) | final | nothing cheaper |
| the exact ones between 11,058 and 11,078 (`y0/mix/k` at 11,077, `y1/c12-hd` at 11,069) | final | nothing cheaper |
| `y2/fields-then-tag` with its award-tag check removed (10,937, 1,494 bits, **wrong**) | final | many one-change repairs, best 1,510 bits, all 11,038 |
| `y1/c12-0` and five forms of snap6-built | early | nothing cheaper |
| r2-bits UNSAFE-cand, -nil-third, -kt, -tag, x6 UNSAFE-z2, and snap6-built with `true` for `tag` | early | no repair under 11,038 |

Total: 24 exact starting points with the final tool and 6 more with the early one, plus 7 wrong ones to repair. Every exact one I collected at 11,078 or less is done.
Left: 56 exact ones from 11,082 to 11,121 (over half only add a branch that never runs or are variants of `y0/mix/k`), and about 130 further repair attempts.

How many neighbours there are: one change to snap5, c10 or snap6-built within 40 lovelace gives 42 other exact programs (screened on an eighth of the test set). Most only add a branch that never runs.

### Worth knowing
- **One bit under snap5, same price:** in `fields-then-tag`, the award's `(case tag ..)` can go round any single item in the payment instead of the whole branch.
  The neatest form is `[#constrData (case kt tag) ..]`, which proves both tags are 0 in one place. 1,510 bits, still 191 bytes and 11,038. File: `candidates/r2-steps/both-tags-1510.src`. Kit `--full`: EXACT on everything the chain can produce, 8 differences of 440,544, all impossible ones. I have not run the judge on it.
- **The gap is now easy to state.** That program without the award-tag check costs 10,937. Proving the tag in 9 bits and about 2 steps would give 190 bytes and under 11,000. The cheapest proof I know costs 15 to 18 bits.
  A new use of a variable costs at least 12, so it has to replace something already there.
- **Comparing serialised start times doesn't help snap6-built:** 11,047, only 8 bits less, and wrong for negative deadlines and for datums with a third field (`q1.src`).

## Checks on best.src
My runs: kit `--full` "EXACT on everything the chain can produce", 8 differences of 440,544, all refunds with an empty redeemers map; judge SAFE on 50,789, and SAFE on 3,789 with `--random 3000`.
`n2.src`: kit quick EXACT, 0 of 20,416, and judge SAFE on 3,789. Its `--full` was not run.
