# Shapes: other structures for the context, and other ways to walk it (session c05188, 31 December 2026)

**No find.** Nothing under a live price; nothing went to keep.sh. Best stays swap 6,229.18, shop 5,934.68, time-lock 4,995.64, owner 3,349.59, secret 2,233.33.
Two small things are new: a second spelling of the way to the purpose with the same bits (`*-given`), and `[o #mkCons x]`, one bit under the shortest known way to a record's field list.

`mk.py` writes the programs, `dev.py` gives bits and run of each device. "Measured" = `check.sh` (0 wrong of 10,002 for every file here; no full check, no budget check). "Counted" = by hand. A bit is 5.5, a step 6.92.

## The devices alone (measured, except the path row's list)
A chain of n records of one field, whole program: bits / run in lovelace.
| Way | Once, bound | n = 1 | n = 3 | n = 5 | Each level more |
|---|---|---|---|---|---|
| written out, first field, any tag | 0 | 74/107 | 154/213 | 234/319 | 40 bits, 53 run |
| written out, dropping by the tag | 0 | 89/130 | 199/281 | 309/432 | 55, 75 |
| `o`, continuation | 82 | 116/150 | 156/340 | 196/531 | 20 (16 and a `\ _`), 95 |
| `f x`, direct, first field | 79 | 129/171 | 161/364 | 193/556 | 16, 96 |
| `u x`, direct, all fields | 60 | 129/171 | 199/364 | 269/556 | 35, 96 |
| `h l`, a list's head opened, direct | 79 | 155/129 | 187/321 | 219/514 | 16, 96 |
| path as a list of numbers, one loop | 209 | 309 | 327 | 345 | 9, not run |

**Break-even.** Against writing out, `o` gains 20 bits and loses 42 of run a level, 68 lovelace; its start is about 470, so 7 first-only openings (4 where the rest is needed too, as BLOCKS.md says). `f` beats `o` only on a pure chain, by 3 + 4n bits, and can't give the rest.

## Ideas
| # | Idea | Bits against the best | Price | Why it lost |
|---|---|---|---|---|
| 1 | purpose handed over as a value, `[[o [o [o K]]] (case i (\ _ #headList))]`: one leftover [] less | 0 real | swap **6,229.29** (847), shop 5,978.79 (792), measured | +4 for the application, -4 for the `\ _`; #headList for #tailList is 0.107 dearer. In the shop it moves bits across the empty strings the wrong way |
| 2 | datum first, transaction waits and is opened last | +20 | swap 6,381.95, shop 6,087.46, measured | the transaction needs a name |
| 3 | `h`: everything is a list, `[h l]` opens its head; context, transaction, purpose, option, datum and outputs alike | +80 | swap 6,700.55, shop 6,441.54, measured | no leftovers and no continuations, but each result needs its own `case`, and the context isn't in a list |
| 4 | opener that eats the list the one before left, `(\ k x _ ..)` | +106 | swap 6,907.49, shop 6,644.15, measured | -12 bits in the purpose chain, but context, transaction and output have a rest that's wanted: they need a dummy or a copy |
| 5 | walker that goes down by itself while there's one field, #chooseList on the rest | +135 | swap 7,876.62, shop 7,657.08, measured | 131 bits more to define; saves 2 openings, 32. Pays from about 5 levels skipped by itself (7 with its own knot), the deepest chain has 2 |
| 6 | all fields on the stack, `(\ w k l (case l (\ a r [w w [k a] r]) k))` | +145 | swap 7,464.91, measured | 135 once and about 28 a use, 22 saved a field from the third on: 8 such fields. Swap has 2, counter 1, escrow 0 |
| 7 | path as data (below) | +90 or more | counted | |
| 8 | path as one number, digits by division | more than 7 | counted | two builtins and the base a level on top of 7's loop; saves at most 9 bits a level |
| 9 | stop on a type with #chooseData | about +120 | counted | 15 bits, six arguments and five branches; a bytestring or number can't stop a walk otherwise, it fails |
| 10 | "always the last field" (purpose, option, datum) | about +100 | counted (owner-two too) | needs a second loop inside the first, and loses the check by tag |
| 11 | two checks in one #equalsData by #mkCons | +16 a pair, +42 for two empty lists, +30 for #listData | counted | a separate test costs 30 and its two sides; joining costs 46 and the same sides. No break-even at any number |
| 12 | purpose consed on the outputs, one loop opens both | about +54 | owner's 3,727.88 (owner-two), others counted | the first round does other work than the rest |
| 13 | `[o #mkCons x]`: the fields as a list through the continuation opener | **-1** for `(case [#unConstrData x] #dropList)` | counted, 47 bits against 48 | about 7 steps and a #mkCons more, 55 lovelace. Needs `o` in scope |
| 14 | `oo = o∘o`, or `[TWICE o]` | +28 to +40 | counted; `3-oo` in p1-amount measured 6,423 | 48 to 60 bits, 16 saved a use, one or two uses |
| 15 | leftover [] in place of a constant | 0 or +1 | `7-join-leftover` in p1-amount | a name is 12, `false` 11, `error` 4 |
| 16 | the rest of the list as the "miss" value: `(case (case SAME r TEST) .. unit)` | - | unsafe, not built | an empty rest picks the second branch, `unit`: with no payment at all it opens |
| 17 | pick (`(case M (\ _ #chooseList))`) on the purpose's list or the price's | +13 or 0 | counted | same 13 bits saved anywhere a #headList stood; the purpose has none |
| 18 | "second element, opened" (`g`) and `o` together in time-lock | +60 | counted | 64 and 82 bits for ten openings; one alone does it at 699 (g) or 687 (o, p3) |

## 7: a path as data
`(\ w p x (case p (\ n q [w w q [#headList [#dropList n (case [#unConstrData x] #dropList)]]]) x))`: 209 bits once with its binding, then 69 + 9n for a path of n numbers (the constant is 21 + 9n).
- Against writing out (40 to 63 a level), a path of 3 saves about 36, one of 4 about 70: six or three paths before it pays.
- Against a helper at 16 to 20 a level it never pays under 7 levels, even with the loop for free. The deepest value anywhere is 5 down (time-lock's start).
- It can't hand on a rest, so two values from one record start twice from the top.

| Contract | Paths | Bits as paths | The same road today | |
|---|---|---|---|---|
| secret | [1], [2,1,0] | 383 | about 200 | +180 |
| owner | [2,1,0], [0,8] | 392 | 302 | +90 |
| time-lock | [2,1,0,0], [2,1,0,1], [0,7,0,0,0], [0,8] | 620 | about 480 | +140 |
| shop | [2,1,0,0], [2,1,0,1], [0,2], [0,9] | 593 | about 340 | +250 |
| swap | the same and two more fields | over 700 | about 420 | +280 |
| counter, two-of-three, escrow | 5, 5 and 9 or more | over 600 | - | loses the same way: each has a helper at 16 to 20, and values that share a record |

## The three contracts held elsewhere (counted only)
- **Counter**: idea 1 for `(case [#tailList q] W)` doesn't fit: W's other use, `(case r W)`, also leaves a list. No `#dropList` opening for 13.
- **Two-of-three**: no opener with a continuation in scope, and its chain is 3 long.
- **Escrow**: 13 would give the 1 real bit that early-w, pick3 and s8h lack, but none of the three has a `(case [#unConstrData x] ..)` that wants the whole field list. Theirs want the first field, where `[O (\ a _ a) x]` is 52 bits against 52, a tie.

## What would have to change
- Shop: 2 real bits less for at most 6 steps (780 real today, 778 needed, 5 are always lost between the strings).
- Swap: a second version of idea 1 that swaps the builtins the other way round (-0.107), twice.
- 13: a program with `o` that opens a record for its whole list on one scored path only.
- Any walker: a chain of five or more records of one field.
