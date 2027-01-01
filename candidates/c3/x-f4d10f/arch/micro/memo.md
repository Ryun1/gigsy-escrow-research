# Same-step swaps: the table, and every pair of them on all eight (f4d10f, arch/micro, 30 December 2026)

**No hit on any of the eight, so nothing went to keep.sh.** No equal-step swap, alone or in a pair with any small change, gets under a target. Five contracts have a program one bit too long that would win.

## The figures checked
Baselines with 0 wrong, priced as the judge does (it averages mem and cpu, rounds both, then rounds the price up). All agree with the task's figures, except counter, which moved.
| Contract | Price | Bits | Bits it can still grow | Too much by |
|---|---|---|---|---|
| swap | 6,229.178 | 847 | 0 | 0.18 |
| counter (best-7775) | 7,774.860 | 969 | 6 | 0.86 |
| secret | 2,233.333 | 317 | 2 | 0.34 |
| owner (not clean) | 3,306.508 | 478 | 1 | 0.51 |
| escrow (best-10289, short constant) | 10,288.569 | 1,471 | 0 | 0.57 |
| time-lock | 4,995.644 | 699 | 4 | 0.65 |
| shop | 5,934.713 | 788 | 3 at the end | 0.72 |
| two-of-three | 5,086.734 | 686 | 1 | 0.74 |

## The table
Measured by `table.py` on small programs, both ways round, v3-costs.json. Steps cost 6.924 each and are included.
| Change | From | To | Bits | Steps | Lovelace |
|---|---|---|---|---|---|
| head by one-branch case | `[#headList L]` | `(case L (\ h _ h))` | +7 | +1 | -0.918 |
| tail by case | `[#tailList L]` | `(case L (\ _ t t))` | +7 | +1 | -0.811 |
| #dropList 1 for #tailList | `[#tailList L]` | `[#dropList 1 L]` | +22 | +2 | +14.900 |
| tail kept where a head went (a pick turned round) | `[#headList L]` | `[#tailList L]` | +0 | +0 | -0.107 |
| drop one place less | `[#dropList 8 L]` | `[#dropList 7 L]` | +0 | +0 | -0.141 |
| drop before taking the tail | `[#dropList 8 L]` | `[#dropList 7 [#tailList L]]` | +19 | +3 | +28.364 |
| branch of case, then one place less | `[#dropList 8 L]` | `(case L (\ _ [#dropList 7]))` | +6 | +1 | +6.783 |
| second element | `[#headList [#tailList L]]` | `(case L (\ _ #headList))` | -13 | -2 | -21.582 |
| element n: case for the head | `[#headList [#dropList 8 L]]` | `(case [#dropList 8 L] (\ h _ h))` | +7 | +1 | -0.918 |
| open a tag-0 record | `(case (case [#unConstrData x] #dropList) (\ a _ a))` | `(case [#unConstrData x] (\ _ f (case f (\ a _ a))))` | +5 | +1 | -1.722 |
| fields by #sndPair | `(case [#unConstrData x] #dropList)` | `[#sndPair [#unConstrData x]]` | +2 | +1 | +10.362 |
| tag by #fstPair | `(case [#unConstrData x] (\ t _ t))` | `[#fstPair [#unConstrData x]]` | -3 | +0 | +12.077 |
| <= for <, sides swapped, branches swapped | `(case [#lessThanInteger 3 5] unit unit)` | `(case [#lessThanEqualsInteger 5 3] unit unit)` | +0 | +0 | -0.105 |
| sides of < swapped | `[#lessThanInteger 3 5]` | `[#lessThanInteger 5 3]` | +0 | +0 | +0.000 |
| = for <= | `[#lessThanEqualsInteger 3 5]` | `[#equalsInteger 3 5]` | +0 | +0 | +0.613 |
| subtract for <= | `[#lessThanEqualsInteger 3 5]` | `[#subtractInteger 3 5]` | +0 | +0 | +4.194 |
| new = old + 1 by adding | `(case [#subtractInteger 5 4] error unit)` | `(case [#equalsInteger 5 [#addInteger 4 1]] error unit)` | +37 | +4 | +31.525 |
| smaller integer constant | `7` | `0` | +0 | +0 | +0.000 |
| a bool where an integer picks a branch | `(case 0 unit unit)` | `(case false unit unit)` | -7 | +0 | +0.000 |
| #equalsData sides swapped, unlike sizes | `[#equalsData x (data 00)]` | `[#equalsData (data 00) x]` | -4 | +0 | +0.000 |
| keys as bytes for #equalsData, both still Data | `[#equalsData x x]` | `[#equalsByteString [#unBData x] [#unBData x]]` | +30 | +4 | -44.104 |
| keys as bytes, one side read outside the loop | `[#equalsData x x]` | `[#equalsByteString $ [#unBData x]]` | +22 | +2 | -61.137 |
| bytes put back into Data to compare | `[#equalsByteString [#unBData x] $]` | `[#equalsData x [#bData $]]` | +0 | +0 | +71.737 |
| #nullList, then case | `(case L false true)` | `[#nullList L]` | -10 | +1 | +14.137 |
| one entry: #chooseList for a head | `(case L (\ h _ h))` | `(case L (case M (\ _ #chooseList)))` | +36 | +5 | +49.675 |
| one redeemer by #nullList | `(case L (case M (\ _ #chooseList)))` | `(case (case M (\ _ #nullList)) error [#headList L])` | +20 | +2 | +17.466 |
| pick by #ifThenElse for a checked head | `(case true error [#headList L])` | `(case L [#ifThenElse true])` | -5 | +0 | -2.301 |
| #ifThenElse for case on a bool | `(case true unit unit)` | `[#ifThenElse true unit unit]` | +20 | +5 | +40.159 |
| three arguments at once | `[#lookupCoin $ $ [#unValueData x]]` | `(case (constr 0 $ $ [#unValueData x]) #lookupCoin)` | +7 | -1 | -6.924 |
| two arguments at once | `[#equalsInteger 3 5]` | `(case (constr 0 3 5) #equalsInteger)` | +13 | +0 | +0.000 |
| the ADA by walking | `[#lookupCoin $ $ [#unValueData x]]` | `(case (case [#unMapData x] (\ p _ p)) (\ _ v (case (case [#unMapData v] (\ p _ p)) (\ _ n [#unIData n]))))` | +64 | +14 | +52.349 |
| name for a function that's used once, against let | `[(\ y y) x]` | `(case (constr 0 x) (\ y y))` | +16 | +1 | +6.924 |
| loop: self last, first cell a hit | `[(\ s (case L [s s])) (\ s h t unit)]` | `[(\ s [(case L s) s]) (\ h t s unit)]` | +0 | +0 | +0.000 |

What the table says:
- **Only four changes are free of bits and cheaper**: tail for head (0.107), one place less in #dropList (0.141), <= for < (0.105), and the #ifThenElse pick for a checked head (2.30, and 5 bits less). The single-change search found no place left where one of them gets a program under its target.
- The order of #equalsData's sides never matters: it pays by the smaller side. Neither do the sides of <, nor the size of an integer below 2^63.
- The paying changes with bits: 5 bits for 1.72 (open a tag-0 record with two `case`s), 7 for 0.92 (head), 7 for 0.81 (tail), and **new: 10 bits for a whole step, 6.92** (`(case (constr 0 a b c) f)` for `[f a b c]`, three arguments or more; each argument past three saves another step and costs 3 bits less). With two empty strings among the arguments, as in the shop, it's 7 bits.
- **New: naming `#headList`** costs 11 bits when it's written four times, and saves a step each time it runs, less what the name costs. On time-lock that is 4 steps net, 27.7 lovelace. It misses by 17.

Why these keep the answer: `case` on a list and #headList or #tailList both fail on an empty list and otherwise give the same part; dropping one place less is used only where the place read moves with it; <= for < swaps the sides and the branches; `case (constr 0 a b c) f` applies f to the same values in the same order. The search also tries changes with no such reason, so any hit would still have needed its own argument.

## What was run
`pairs/` (Rust, run through `run.sh`): takes a program, makes every change at every place, prices it as the judge does and tests it on all the stored transactions. "Micro" changes are the table's, plus every single name, builtin or constant put in the place of every other, arguments and branches swapped, dropped, wrapped or turned round: 1,600 to 11,000 a program. "Whole moves" are the lab search's own rearrangements, all of them and not a sample. About 403 million programs were made, repeats counted. Every search tests all stored transactions (10,002 or so; escrow 14,046).

First changes opened, out of all. A few parts ran out of time, so the shares are as logged; within an unfinished part the last one opened may be partly done.
| Contract | Single changes | Table x any small | Any small x any small | Whole move x any | Spread over right programs | Hits |
|---|---|---|---|---|---|---|
| swap | all | 263/263 | 5,710/5,742 | 1,188/1,190 | 20 still waiting | 0 |
| counter 7,775 | all | 305/305 | 6,572/6,580 | 708/720 | closed | 0 |
| secret | all | 83/83 | 1,653/1,653 | 77/77 | closed | 0 |
| owner | all | 154/154 | 2,531/2,634 | 238/238 | closed | 0 |
| escrow | all | 514/515 | **not run** | **402/2,650** | closed | 0 |
| time-lock | all | 215/215 | 4,270/4,272 | 344/344 | closed | 0 |
| shop | all | 257/257 | 4,789/4,930 | 1,184/1,190 | closed | 0 |
| two-of-three | all | 219/219 | 4,148/4,228 | 611/616 | 307 still waiting | 0 |

"Closed" means every right program reachable by single changes, within 50 to 90 lovelace counted by the bit, was opened; at most eight of one price were kept, so it isn't a proof.

## One bit over, five times
The nearest misses, each with its run cost already under the target. One bit less at no more than this cost wins.
| Contract | File | Bits | Bits too many | Room for the bit |
|---|---|---|---|---|
| swap | `near/swap-848.src`: the datum opened to the amount by a second `case` | 848 | 1 | 7.66, a whole step |
| escrow | `candidates/c3/escrow/w-0d26ba/early-w.src` (known; verify passes) | 1,472 | 1 | 22.0, three steps |
| time-lock | `near/time-lock-704.src`: context opened by two `case`s | 704 | 1 | 1.08 |
| shop | `near/shop-792b.src`: quant-1-tom's layout, value taken by `case` | 792 | 1 | 0.20 |
| counter | `near/counter-976.src`: one head by `case` | 976 | 1 | 0.06 |
Secret: 324 bits is 5 over. Two-of-three: 693 bits is 6 over with 0.18 to spend; 651 bits is 4 over with 26 to spend. Escrow has two more, 10 and 5 bits over: `seeds/escrow.list`.

Searches started from the near misses, no hits:
- table x any and whole move x any: swap-848, counter-976, time-lock-704 and 710, shop-792, 793 and 795, two-of-three-651, secret-324, owner-483, quant-1-tom's shop (785 bits) and tl-fA (693). shop-795 stopped at 1,151 of 1,194 whole moves; swap-855 at 94 of 657.
- any small x any small: shop-792 (4,959 of 4,960), swap-848 (5,787 of 5,792), time-lock-704 (4,184 of 4,504), counter-976 (5,180 of 6,720).
- early-w: table x any 566 of 567; whole move x any about half (six parts, each stopped near 350 of 703 but one at 83; `log/q-escrow-1472-2082.mix`); the spread not closed (199 waiting). **This has the most room of the five and is the least finished.**

For the shop I also placed the value's name at every level round the two empty strings, with every split of the unused names (`hand/shop.py`, 48 programs): every one with the cheaper value reading is 792 bits or more, and 791 is the most that fits.

## Not clean, or false
- **False escrow finds.** Between 20:55 and 21:09 UTC the shared test file had lost its hard cases, and 252 "finds" came out, down to 10,184. They come from the search, not from a design. All 252 fail on the repaired file (150 or 151 of 14,046 wrong). They are one kind: the winner's credential is never opened, so an award to a script passes, and the poster's key is compared with something that isn't the winner's key. Example: `false/UNSAFE-escrow-10184.src`, which fails verify.sh at fast.sh and "hostile tags"; all are in `false/all.json`.
- **Ennyw's two entries under ours aren't exact.** Two-of-three 5,074 refuses 880 of our 10,003 transactions that the organiser's allows. Escrow 10,223 lets out 6 of 14,046 (already in `escrow-new/memo.md`).
- The owner's changes were tried with the others; none is cheaper, so there's nothing to report as not clean.
- `two-of-three/w-0d26ba/n5b.src` (697 bits) is near a byte too, but its own memo there says it breaks the batch budget, so I left it.

## What carries over
- A tie won't be broken by equal-step swaps: they're used up. It takes one bit, not a cheaper builtin.
- Constants of bytes or Data split the program into parts that fill separately: count both sides (`hand/shop.py` does).
- `run.sh NAME smooth --secs 55 --slack 60 --same 2`, with `SRC=file.tok`, shows in under a minute how far any new layout is from each byte. Worth running on every new layout.

## A trap in the logs
`log/counter.smooth` has 384 HIT lines. They were made against the old counter target (7,858) and price from 7,774.860, the live program's own price, to 7,818.860: none is better. No other log has one.

## Left to do
Escrow: the live program's other whole moves (`run.sh escrow mix --part k/40`, k from 6), any x any, and early-w in smaller parts. About a minute a part, and at least 34 parts for the first.
