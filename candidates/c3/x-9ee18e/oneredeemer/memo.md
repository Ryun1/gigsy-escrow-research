# Escrow: "exactly one redeemer" in 33 bits (agent oneredeemer, session 9ee18e, 31 December 2026)

**No find.** The cheapest right proof on UNSAFE-d-single is **36 bits in one place: `w-address-pick.src`, 10,209.74, 1,458 bits, run 2,069.7, 0 wrong of 17,418**. It's the same size and run as c05188's two-b and nearly the same program, so not new. It lacks 3 bits, with 7.2 of run to spare. Nothing at 35 or less.
Nearest new program: `UNSAFE-sb-slot.src`, 10,183.25, 1,461 bits, 1 wrong of 17,418. It's a new layout, but wrong, and 10.2 of run short even without its hole.

Measured = check.sh (17,418 cases) and fractions/price.py, by `gen.py`, `more.py`, `base.py`. Counted = by hand, not built. No search was run. verify.sh wasn't run: nothing right came near the live price. For sweep.py see the end.

## 1. The room, seen another way
`UNSAFE-base-no-tag-no-single`: neither the redeemer's tag nor "one redeemer" proved: 1,407 bits, run 2,000.4 (award 2,609.7, refund 1,391.0). Both facts together may cost **48 bits with 76.6 of run, or 56 with 32.6**.
| Program | Both facts, bits | Run |
|---|---|---|
| live | 56 | 33.4 (0.8 too much) |
| d6b | 53 | 41.6 |
| two-a | 51 | 69.3 |
This is a better start for a repair than d-single: it leaves the tag open too. The base throws the signature's result away for 8 bits, which a proof gets back.

## 2. Which facts or builtins could do it
| Candidate | Exact? | |
|---|---|---|
| no mint, withdrawal, certificate, vote | no | native scripts and keys fill those without a redeemer; a second lock is an input |
| one input at a script | no | a native script's input has no redeemer |
| datums map | no | unrelated to redeemers |
| own purpose is the map's first or last key | no | others may follow or precede |
| map == {Constr 1 [own]: redeemer} | yes | over 100 bits, counted |
| #unValueData on the map | - | its keys are never bytes, so it always fails |
| `[#unValueData [#mapData TAIL]]` | yes | 30 bits on top of the tail |
| length of an array made from the tail, 0 as a constructor's tag | yes | 38 bits over `kt`, and the tail |
| #headList, #indexArray, `case` with one branch | - | they fail when an entry is **missing**, the wrong way round |
| #mkCons, #constrData, #listData with the tail | - | the tail is a list of pairs, even when it's empty: they fail always |
| #dropList by a big number, looping on the tail | - | the cost doesn't depend on the list; a loop needs the same `case` as `error` |
I found no builtin that refuses a second entry by itself. So: open the map (15 with its application), reach the tail (19, or 10 by `case` when a function waits for it), then ask the tail (`case`, #chooseList or #nullList).

## 3. Built
Run in brackets: award, refund. Live is 2,662.6 and 1,405.0.
| File | Price | Bits | Run | Wrong | Idea |
|---|---|---|---|---|---|
| UNSAFE-sb | 10,183.25 | 1,461 | 2,661.8, 1,424.7 | 31 | **`case` opens a list and a pair the same way.** Tag 0 gives the map, tag 1 `[#unConstrData bnd]`; one `(case .. (\ _ l ..))` then gives the map's tail or `[start]`. A full `l` gives `[#lessThanEqualsInteger start]`, an empty one `[#equalsData cre]`. The fields pick the key or the deadline |
| UNSAFE-sb-slot | 10,183.25 | 1,461 | the same | 1 | the same with `tag` in the payment's datum slot |
| UNSAFE-sb-slot1 | 10,183.25 | 1,461 | the same | 6 | `tag` as the payment's own tag |
| ift-constr | 10,264.15 | 1,477 | 2,660.4, 1,411.9 | 0 | **guard and tail in one: `(case MAP [#ifThenElse SAME])`** is the tail if the keys differ. The refund's start is wrapped in a `constr` so that `case` opens it too |
| ift-unit | 10,267.61 | 1,477 | 2,660.4, 1,418.8 | 0 | the same, tag 1 gives `unit` and the refund holds both numbers |
| UNSAFE-ift-dl | 10,216.23 | 1,468 | 2,660.4, 1,404.0 | 154 | the same, tag 1 gives `[deadline]`. The tag isn't proved on an award: the tail of `[deadline]` is empty as well |
| UNSAFE-ift-bound | 10,315.07 | 1,481 | 2,660.4, 1,425.7 | 153 | the same, tag 1 gives the bound's pair |
| UNSAFE-ift-both | 10,280.71 | 1,479 | 2,660.4, 1,445.0 | 184 | #ifThenElse once, outside both paths |
| UNSAFE-ift-no-tag | 10,127.03 | 1,452 | 2,646.6, 1,415.5 | 265 | the same without the tag |
| UNSAFE-start-tail-named | 10,308.12 | 1,472 | 2,734.6, 1,425.6 | 31 | sb's list also makes the pick at the winner's address |
| UNSAFE-pick-fs | 10,312.65 | 1,478 | 2,694.0, 1,475.3 | 137 | the pick chooses the redeemer's fields or `nil`; a second redeemer sends an award down the refund's path |
| UNSAFE-pick-tail | 10,381.20 | 1,482 | 2,739.8, 1,478.6 | 46 | the pick is also the choice by tag: tag 1 gives a long list |
| UNSAFE-pick-path | - | 1,548 | | 1,096 | the pick chooses between both paths and the refund's. Refuses scored transactions |
| map-lambda | 10,316.11 | 1,483 | 2,683.4, 1,404.9 | 0 | all inside tag 0's branch; same price as escrow2's fc |
| tail-end | 10,426.29 | 1,497 | 2,675.6, 1,456.9 | 0 | the tail is the last thing asked |

**sb's hole.** A lower bound without a start is `Constr 0 []`, so tag 1 then gives an empty `l`, as one redeemer does: `Constr 1 [winner]` is paid. With `tag` in the datum slot only `Constr 1 [winner, hash]` is left, no start, and an output holding that hash. In the payment's own tag it's a script winner with a hash. One slot too few: `kt`, `tag` and "nothing after the winner" are three facts for two slots.

## 4. Counted only
Bits over d-single for the proof (room 33, or 41 at 18.8 of run).
| # | Idea | Bits | |
|---|---|---|---|
| 1 | `(case t error ..)` on the tail by name | 44 | 21 to name it, 23 to ask |
| 2 | half-applied `[#chooseList t]` in O at the winner's address | 36 | two-t's; 21 and 15 |
| 3 | the same pick where the outputs are fetched | 56 or more | no opener is saved there |
| 4 | the pick without a name for the map, inside the award | 16 | but the refund then needs its own signature search: 60 or more in all |
| 5 | the pick at a place both paths reach | 16 to 23 if it replaced `(\ _ #headList)` or `#headList` | **none exists after the signature is known that a refund with two redeemers survives.** The winner's address, outputs, value and key are the award's alone |
| 6 | the pick's second answer taken from a leftover `[]`, first answer `unit` | about 36 | wrong: refuses refunds with several redeemers |
| 7 | final `unit` replaced by a function of head and tail | 27 and a guard | the refund has to end in a list too |
| 8 | tail in place of the input test's `false` | +1 and the route | the wrong way round: an empty list counts as a hit |
| 9 | the search W over the map | - | W opens with #unListData; a search fails at the end, and here the end is the good answer |
| 10 | W's hit as #tailList or #dropList | - | the signature then loses the map; #dropList wants its number first |
| 11 | `[#dropList tag MAP]` | - | with tag 1 and two redeemers it looks like one: lets out `Constr 1 [winner]` |
| 12 | the datum's fields as tag 1's list, so one #tailList serves both | 38 and a name | d6b's bits, 11 dearer on a refund |
| 13 | winner's record or bound chosen first, one opener, one pick | over 50 | the opener's result needs a name on both paths |
| 14 | `tag` in a payment slot, refund's tag by its own `case` | 59 for both facts | two-a has 51 |
| 15 | the last lambdas that throw away `[]` | - | no builtin ends in `unit` from a list; agrees with proofs and e-left |

## 5. What's worth having from this
- **#ifThenElse for the live program's `(case [#equalsData cre KEY] #tailList)`: same bits, 2.2 cheaper on an award, 1.1 on average.** The live program needs only 0.78. BLOCKS.md has the form for a head; this is the guard and the tail. It needs `case` to open what tag 1 gives as well, and that costs a refund 14 bits here. A refund that gets a list or pair at no extra bits and steps would win. By count, what tag 1 gives and the refund's test may take 128 bits together; the best I have is 133, `UNSAFE-ift-dl`, with the hole above.
- For c05188's solver: rows `ift-constr` (tag and one redeemer, 70 bits over the base, award +50.7, refund +20.9) and `ift-unit` (70, +50.7, +27.8), both right on the 17,418 cases. Neither is under 38 bits.
- For the repair tool: `UNSAFE-base-no-tag-no-single.src` with the last expression open (sizes above), and `UNSAFE-ift-dl.src`, 5 bits over and the tag open.

## 6. The coordinator's open places (`wraps.py`, measured unless it says counted)
**The map has a name for nothing in d-single:** `(\ _ ..)` round the second value can be `(\ m ..)` round the whole last expression, still 1,422 bits. After that a proof on the award costs 27 for `[#unMapData m]` and what asks it.
| File | Bits over d-single | Price | Where |
|---|---|---|---|
| **w-address-pick** | 36 | 10,209.74 | the pick inside O at the winner's address |
| w-winner-tail | 57 | 10,272.11 | round `(\ w ex ..)`: `(case TAIL error ..)` |
| w-winner-pick | 74 | 10,419.81 | the same place, the pick chooses the branch or `unit` |
| w-own-tail | 57 | 10,272.11 | beside the own-input test, at the hit |
| w-own-pick | 76 | 10,419.81 | the own-input test compares the picked reference |
| w-range-tag | 113 | 10,618.65 | inside `(\ bnd closed _ g ..)`: map from g, tag asked separately |
All six are right on the 17,418 cases.
- **`(\ bnd closed _ g ..)`, counted:** the map from g is `(case g (\ _ #headList))`, 37 bits, against 12 for the free name. It also covers both paths, so the tag has to be asked again. Choosing the path there (`(case tag F0 F1)` in O) needs the signature twice, 61 bits.
- **`(\ red ..)`, `(\ own opt _ ..)`, `(\ cre dl nil _ ..)`, counted:** g doesn't exist yet, and the route to the map from tx is 87 bits (BLOCKS.md).
- **Inside O, counted:** O opens constructors only, so the map never goes through it. A branch for "no fields" would be the same for every call and says nothing about the map. O can only help through its first argument, and that's w-address-pick.
- In one place with the free name the text is 33 before the question, and the smallest question is 19 (`(\ _ #nullList)`) or 23 (`(\ _ #chooseList)`). So it must replace 19 or 23 bits that do the same job. The winner's address gives 20. I found no place that gives more.

## The coordinator's note: builtins named at the root (`named.py`, measured)
| #headList named | Bits | Run |
|---|---|---|
| UNSAFE-d-single, live | +5 | -3.5 |
| d6b, two-a, sb-slot, ift-dl | +8 | 0 |
Each use is a step less, but binding costs three steps on every path: an award mostly gains 13.9, a refund loses 6.9 to 13.9. It doesn't pay in any of them.
The finished runs (one whole part of 4 to 34 bits, up to 33 longer, 94 of 96 parts) agree with this: every way I counted in one place costs 36 or more.

## Why 33 looks out of reach (an argument, not a proof)
Route 34, or 25 when a function waits for the tail. Asking costs at least a `case` and a leaf. Only 4 to 8 bits come back from the signature's thrown-away result. To get under 33 the question itself has to replace a choice that's there anyway. d6b does that with cre against deadline, two-a and w-address-pick with the address, sb with the start; they land on 38, 36 and 39.

## Not checked
verify.sh, the full check, batch budgets, other purposes, for every file here. The counted rows.
**sweep.py wasn't run on anything**: I queued it, it was still waiting, and I took it out of the line since nothing here wins. check.sh's 17,418 cases include the contexts sweep.py added (two and three redeemers, deadline 0), all but deadlines of 2^63 or more either way. Run it before building on any file here that isn't marked UNSAFE.
