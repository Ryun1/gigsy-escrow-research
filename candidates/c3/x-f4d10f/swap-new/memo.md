# swap: the one-redeemer check picks an element (30 December 2026)

**Best: `n2v.src`, 6,229.178, so 6,230.** 847 bits, 108 bytes, 157 steps, 16,397 mem, 7,365,759 cpu. It was 6,320.011 (`s1.src`, posted price 6,321). keep.sh ran the full check and kept it as `candidates/c3/swap/best-6230.src`.

    [(\ o [o [o (\ _ t i (case [#tailList i] [o [o [o (\ m f _ _ _ [(\ s (case [#unListData (case t (\ _ #headList))] [s s]))
      (\ s [o (\ a v r (case (case [#equalsData a m] false (case f (\ p g [#lessThanEqualsInteger [#unIData (case g (\ _ #headList))]
         [#lookupCoin [#unBData p] [#unBData [#headList g]] [#unValueData GUARD]]]))) (case r [s s]) unit))])])]]]))]])
     (\ k x (case (case [#unConstrData x] #dropList) k))]
    GUARD = (case v (case [#unMapData [#headList [#dropList 8 t]]] (\ _ #chooseList)))

## The idea
`case` hands a list's head and tail to its branch. `#chooseList` with a list already in it waits for exactly two arguments and returns the first if that list is empty, else the second. So

    (case LIST (case MAP (\ _ #chooseList)))      is the head of LIST if MAP has one entry, else the tail of LIST

That is `[#headList LIST]` and the one-redeemer check in one. The tail is a list where the next builtin wants Data, so a second redeemer stops the program there.
Before: `[#headList L]` and `(case [#tailList M] error ..)`, 49 bits and 15.6 of builtins. Now: 35 bits and 11.4 of builtins, a step fewer: 14 bits, 1 step and 4.1 of builtins less.
That gives 848 bits. Name by `#headList` and amount by a second `case` is 1 bit less for 7.84 more to run, and that bit crosses a byte (847).

## Layouts (all measured; `combos.py` writes and prices them)
| File | Price | Bits, steps | Why |
|---|---|---|---|
| sw11, sw12 | 6,320.506 | 862, 158 | start |
| sw0d | 6,320.401 | 862, 158 | start |
| sw9 (sw9s2, sw9s3 the same) | 6,320.119 | 862, 158 | start |
| s1 (0d26ba) | 6,320.011 | 862, 158 | start: info by #tailList |
| n1h, n1v: guard on the amount, or on the value | 6,265.337 | 848, 157 | datum walked with two cases |
| **n2v**, n2g: guard on the value, or on the name | **6,229.178** | 847, 157 | 1 bit less, 108 bytes |
| combos `*-outs-*`: guard on the outputs | 6,330.918 to 6,395.689 | 860 to 864, 159 to 162 | reaching the outputs by `(case t (\ _ #headList))` was already as cheap |
| combos `*-maker-*`: expected address in place of `false` | 6,265.337; 6,273.178 | 849; 848, 157 | 1 bit more |
| combos `*-list`: the search takes the list, rest handed on | 6,286.107; 6,293.949 | 850; 849, 160 | the hit must eat the rest: 2 bits and 3 steps more |
Datum opened outside or inside the loop, self argument first or last: the same price every time.
The next byte starts at 839 bits: 8 bits less, worth it for up to 6 steps more. Not found.

Counted on paper only: an opener that takes a list (dearer by over 60 bits); a chooseList that also gives the final `unit` (17 bits more than the guard); one record function shared by the datum and the outputs. Without the guard, every change that saves a bit costs 7.8 or more to run, and each `case` for a #headList or #tailList costs 7 bits for 0.8 to 0.9.

## Why it's exact
- **Purpose.** The purpose's fields are dropped by its own tag. A spend (tag 1, two fields) leaves the datum option. A mint leaves its policy, bytes, and unConstrData fails. A withdrawal, certificate, vote or proposal runs out of fields, and `case` on [] with one branch fails.
- **No datum.** None has no fields: the same failure.
- **One redeemer.** `unit` is reached only after a comparison that says yes, and that comparison needs the value, which goes through the guard. With two or more redeemers, on any purposes and in any order, the guard gives the tail of the output's fields. That's a list, never Data, so unValueData fails and the whole program with it. The organiser's refuses that transaction whatever its outputs are, so failing early is right. An empty map fails too.
- **Any output.** A miss (other address, or too little) goes on to the rest; an empty list fails. Outputs in any order or number.
- **Address** whole, staking part included. **Amount**: lookupCoin gives 0 when the token is absent, like quantity_of; amounts of 0 or less behave as the organiser's.
- The redeemer is never read. A mint or withdrawal in the same transaction needs a redeemer only if a script does it, and then there are two and it's refused, as in the organiser's.

## Checks on n2v
- `keep.sh` through slot.sh: KEPT, exit 0, the full check.
- `moves.sh --check`: 0 of 10,002 wrong (n1h, n1v and n2g too). The combos other than those are only priced.
- `attack.py` (0d26ba's): 60,000 cases against the organiser's, 16,318 accepted, 0 different (n2v and n2g).
- `c3.py other`: all 6,840 other uses refused.
- `bud.py`: 440 outputs to others, 7.4% of mem and 10.9% of cpu (organiser's 12.6% and 14.6%); 200 payments that are too small, 9.4% and 10.0%; three outputs of 1,240 tokens, 7.5% of cpu.

## For the other contracts
1. **One redeemer**: `(case L (case MAP (\ _ #chooseList)))` in place of any `#headList` whose result goes into a builtin that wants Data or into the opener. About 14 bits, a step and 4 lovelace. Try shop, counter and escrow where they check for one redeemer.
2. **Any yes-or-no test whose failure must refuse**: `(case L [#ifThenElse TEST])` is the head of L if TEST, else its tail, which then fails. In place of `(case TEST error ..)` and a `#headList`: 5 bits less (the coordinator reports it measured on the counter). Against a one-branch `(case TEST ..)`, where false is the good answer, it saves nothing: see the end.
3. Never where the next user accepts a list, and only where the picked element is always used before `unit`.

## Every builtin call
Tables by `table.py FILE.src`. The largest: equalsData 135.620 (the address has a staking part), unValueData 68.099 and 98.311, lookupCoin 17.959.

### sw9
| Call | cpu | mem | lovelace | second transaction |
|---|---|---|---|---|
| unConstrData | 24,588 | 32 | 3.619 | same |
| dropList | 116,711 | 4 | 8.646 | same |
| unConstrData | 24,588 | 32 | 3.619 | same |
| dropList | 116,711 | 4 | 8.646 | same |
| tailList | 81,663 | 32 | 7.734 | same |
| headList | 83,150 | 32 | 7.842 | same |
| unConstrData | 24,588 | 32 | 3.619 | same |
| dropList | 118,668 | 4 | 8.787 | same |
| unConstrData | 24,588 | 32 | 3.619 | same |
| dropList | 116,711 | 4 | 8.646 | same |
| unConstrData | 24,588 | 32 | 3.619 | same |
| dropList | 116,711 | 4 | 8.646 | same |
| unListData | 25,933 | 32 | 3.716 | same |
| unConstrData | 24,588 | 32 | 3.619 | same |
| dropList | 116,711 | 4 | 8.646 | same |
| equalsData | 1,880,192 | 1 | 135.620 | same |
| headList | 83,150 | 32 | 7.842 | same |
| unIData | 20,744 | 32 | 3.342 | same |
| unBData | 20,142 | 32 | 3.299 | same |
| unBData | 20,142 | 32 | 3.299 | same |
| headList | 83,150 | 32 | 7.842 | same |
| unValueData | 864,478 | 100 | 68.099 | 1,248,298, 144: 98.311 |
| lookupCoin | 248,283 | 1 | 17.959 | same |
| lessThanEqualsInteger | 43,837 | 1 | 3.218 | same |
| dropList | 128,453 | 4 | 9.492 | same |
| headList | 83,150 | 32 | 7.842 | same |
| unMapData | 24,623 | 32 | 3.622 | same |
| tailList | 81,663 | 32 | 7.734 | same |

28 and 28 calls, 372.230 on the first

### n2v
| Call | cpu | mem | lovelace | second transaction |
|---|---|---|---|---|
| unConstrData | 24,588 | 32 | 3.619 | same |
| dropList | 116,711 | 4 | 8.646 | same |
| unConstrData | 24,588 | 32 | 3.619 | same |
| dropList | 116,711 | 4 | 8.646 | same |
| tailList | 81,663 | 32 | 7.734 | same |
| unConstrData | 24,588 | 32 | 3.619 | same |
| dropList | 118,668 | 4 | 8.787 | same |
| unConstrData | 24,588 | 32 | 3.619 | same |
| dropList | 116,711 | 4 | 8.646 | same |
| unConstrData | 24,588 | 32 | 3.619 | same |
| dropList | 116,711 | 4 | 8.646 | same |
| headList | 83,150 | 32 | 7.842 | same |
| unListData | 25,933 | 32 | 3.716 | same |
| unConstrData | 24,588 | 32 | 3.619 | same |
| dropList | 116,711 | 4 | 8.646 | same |
| equalsData | 1,880,192 | 1 | 135.620 | same |
| headList | 83,150 | 32 | 7.842 | same |
| unIData | 20,744 | 32 | 3.342 | same |
| unBData | 20,142 | 32 | 3.299 | same |
| headList | 83,150 | 32 | 7.842 | same |
| unBData | 20,142 | 32 | 3.299 | same |
| dropList | 132,367 | 4 | 9.774 | same |
| headList | 83,150 | 32 | 7.842 | same |
| unMapData | 24,623 | 32 | 3.622 | same |
| chooseList | 132,994 | 32 | 11.435 | same |
| unValueData | 864,478 | 100 | 68.099 | 1,248,298, 144: 98.311 |
| lookupCoin | 248,283 | 1 | 17.959 | same |
| lessThanEqualsInteger | 43,837 | 1 | 3.218 | same |

28 and 28 calls, 376.213 on the first

# For the attackers: every use of the trick in n2v (swap, 6,230)

| Where | Picked when there's one redeemer | Picked otherwise | What fails on it |
|---|---|---|---|
| `(case v (case REDEEMERS (\ _ #chooseList)))`, v is the output's fields after the address | the value (Data) | the fields after the value: `[datum, script]`, a list | #unValueData, which wants Data |

- **Always before `unit`.** `unit` is the second branch of one `case`. Its test is `false` for another address, and otherwise a comparison that can't be worked out without the lookup, the lookup not without unValueData, and unValueData not without the pick.
- **Never reached** when no output has the maker's address: the search runs to the end of the list and fails, so skipping the redeemers there does no harm.
- **An empty redeemers map** fails in `case` (one branch).
- n2g is the same with the name: picked `name`, otherwise `[amount]`, and #unBData fails on a list. It isn't handed in.

# Time-lock, escrow and shop (second task, same evening)

**No find.** Time-lock stays at 4,996 and the escrow at 10,289 (10,288.569). The shop's 5,935 was already kept by another session when `shop-new/q7.src` (the same price, 5,934.713) reached the end of the queue, so mine wasn't kept.

## Why the picker doesn't pay there
The picker replaces a refusal, `(case TEST error NEXT)` or `(case [#tailList M] error NEXT)`: 11 to 30 bits. In these two contracts a refusal costs 6 bits already, a `case` with one branch: `(case TEST NEXT)`, where the good answer is false. The picker itself is `(case L [#ifThenElse TEST])`, 25 bits and L, against 19 and L for #headList: also 6 more. So it's level at best, and only if some element that TEST doesn't need is picked by #headList and never by a `case` that hands it over for free.
- **Time-lock.** The elements are the start, the time it opens, the owner and the signers. The first two are inside the test. The owner and the signers' list come out of a `case` for nothing or as a waiting list.
- **Escrow.** Both tests have false as the good answer and one `#chooseList` waits for the redeemer's extra fields and the map's tail, 19 bits for two checks. To use the map's tail in a picker it has to be named (at least 16 bits).

## Measured (all 0 wrong on --check: 10,002 time-lock, 14,046 escrow)
| File | Price | Bits, steps | Idea | Why it lost |
|---|---|---|---|---|
| timelock/t1 | 5,152.129 | 723, 123 | the owner picked by `#ifThenElse` on "opens <= start" | 24 bits: the signers and the datum's fields need names. It also tests the time again for every signer |
| **timelock/t2** | 5,037.922 | **704**, 120 | context opened as a pair, without #dropList | **1 bit over**. At 703 it would be 4,993.92, so 4,994, 2 under our best |
| escrow/e3 | 10,425.170 | 1,488, 249.5 | the winner's credential picked through the opener, on the map's tail | 17 bits over 10,289's |
| escrow/e2 | 10,432.094 | 1,494, 250.5 | the winner picked by the map's tail | 23 bits over |
| escrow/e1 | 10,584.864 | 1,514, 253.5 | the same, tail pushed | 43 bits over |
| escrow/e0 | 10,300.553 | 1,471, 250 | early opening of the redeemer with 10,301's way to the winner | the same price as 10,301 |
None is cheaper than our best, so none went to verify.sh, batch.py or keep.sh. t1 and t2 would still need batch.py.

Use of the trick in the measured files, if anyone builds on them:
| File | Picked when good | Otherwise | What fails |
|---|---|---|---|
| t1 | the owner | `[opens]`, a list | #equalsData; reached for every signer, and `unit` needs it |
| e1, e2 | the winner | the redeemer's fields after the winner, a list | #mkCons onto a list of Data; the payment needs it |
| e3 | the winner's credential | the address's fields after it, a list | #unConstrData; the poster's comparison needs it |

## Nearest
- `timelock/t2.src`: 1 bit, worth 2. By hand I found no bit that costs less than 1.0 to run.
- `candidates/c3/escrow/w-0d26ba/early-w.src` (1,472): 1 bit, worth 23. The one known bit costs 10 steps on an award and lands on 10,301. A bit is worth it up to 6 steps on one path.
- A shared "first field" helper in early-w: 12 bits more. A named `(\ a _ a)`: 7 to 8 more. A named `(\ _ #headList)`: 6 more. Counted on paper.
- Shop: 3 bits from 786. The leftover [] can't feed the guard: `#chooseList` wants the head and tail of the list being picked from, and those already come from its `case`.
