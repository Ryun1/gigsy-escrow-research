# field9: a shorter way to the redeemers (398a15, 30 December 2026)

**No find. Nothing reaches the redeemers map in under 87 bits: the search shows it for its class, a count by hand covers the rest.** Nothing went to keep.sh. Bests at the start: shop 5,934.68, swap 6,229.18, counter 7,720.39 (u0, 975 bits), escrow 10,288.57.
`mk.py` writes the programs, `quick.py` gives bits and steps, `p.sh` prices and checks them, `routes.py` prices a route alone, `enum/` is the search.

## The routes, for f4d10f's search
`t` = the transaction's fields after the first. M = `[#unMapData [#headList [#dropList 8 t]]]`. Bits and run are measured by `routes.py`, with a name at 12 bits.

| Route | Bits | Run | Needs | Gives, with one redeemer / with more | Over a program without the check |
|---|---|---|---|---|---|
| M | 87 | 90.5 | t | the map as a list | |
| `[#unMapData [#indexArray [#listToArray t] 8]]` | 87 | 119.6 | t | the same | same bits, 29 more run |
| `(case M (\ _ #chooseList))`, today's pick | 116 | 125.1 | t, two values waiting | the first / the second | **+103** in place of a #headList |
| the pick in place of an `#fstPair` | 134 with the pair's name | 150.4 | t, a pair whose second part is refused by the next step | first part / second | **+99**; none of the four takes only the first part |
| `(case M (\ _ #nullList))` | 112 | 125.4 | t | true / false | **+101**, only in place of a literal `true` where false refuses |
| `[#tailList M]` | 106 | 119.0 | t | [] / not empty, a list of pairs | |
| `(case [#tailList M] error K)` | 117 + K | 125.9 | t | K / fails | +117 anywhere |
| `(case [#dropList 8 t] (\ m (case [#unMapData m] (\ _ #chooseList))))` | 119 | 117.3 | t, **one** value x waiting | the fields after the redeemers (never empty) / x | new; no use found |
| `[#lengthOfArray [#listToArray M]]` | 125 | 151.6 | t | 1 / the count | |

**The two to try as parts** are the `true` one (+101) and the 119. The first needs a layout in which a hit depends on a literal `true`. In the shop and swap the only literal is the `false` for a wrong address. Turning the test round gives a `true` there, but on the path of a *wrong* address: with two redeemers it would then count as a hit. That's a hole.

## Why not less than 87
To act on the number of entries, a program must open the map, take it out of the list, and get to position 9.

| Step | Least | Cases |
|---|---|---|
| open the map | 15 | Only #unMapData. #unValueData fails on these keys. #equalsData needs the expected map in hand. #serialiseData's length depends on the redeemer, which anyone chooses. #chooseData only sees that it's a map |
| take it out | 19 | #headList. By `case`: 6 bits, but the map then needs a name and #unMapData can't be the branch, because it's also handed the rest: 90 in all. #indexArray does this and the next step for the same 72 |
| 8 along | 41 | #dropList and a number. Every number up to 63 is 18 bits, so a shorter list or smaller step gains nothing. One at a time costs at least 10 each; any loop that carries on from a list is over 80 |
| the list | 12 | a name |

- **A number in hand.** The only numbers are tags (0, 1, 2) and the datum's own, which anyone chooses. A name would save 6 bits, but there's no 8.
- **The tag as the drop.** `[o K [#constrData 8 t]]` is 69 + K against 59 + K for `(case [#dropList 8 t] K)`.
- **One function for two uses** pays from 33 bits in common (57 if it has a hole). The largest shared pieces are `[#headList [#dropList n t]]`, 54 with its hole, and `(\ _ #headList)`, 19.
- **The program's own loop.** It opens each element as a record. The transaction's fields are lists, maps, numbers and records in turn, so it fails at the first one (reference inputs).
- **The entry.** Its key gives the reference, but the shop and swap don't need it. The counter and escrow get it free, because they open info for the datum anyway. The map has no datum. The entry's redeemer isn't safe as a refusal: it's Data and anyone chooses it.
- **Fields 9 to 16 whole.** #equalsData would need the redeemers, datums and transaction id built.
- **Escrow** doesn't have the 87. It arrives by the signers' search, which ends in a waiting #headList. Its check is about 25 bits (hand count: #unMapData 15, `case` and `\ _` 10) plus a shared #chooseList. The brief's figure holds for the other three only.

## The search (`enum/`)
It runs every term over the names in hand on two contexts that differ only in the number of redeemers, and keeps one term per result. Terms are 32 builtins (list, pair, Data, array, choose, comparison), numbers 0 to 15, the small constants, application, and `case` with a branch that is a value or a lambda. `let` adds a name for a value used more than once.

| Question | Up to | Names | Result |
|---|---|---|---|
| reaches the map | 88 bits, with `let`, no pruning | t | first at 87 |
| a result a program could act on | 88 bits, with `let`, no pruning | t | none |
| the same | 120 bits, with `let` | t, an output's fields | #tailList at 106, #nullList at 112 |
| the same | 138 bits | t, an output's fields, [redeemer, info], a leftover [], one unknown value | nothing under +101, except the 119's list of the fields after the map (+80 over that list), which no program wants |
| outputs *and* map handed to one function | 144 bits | t | 144, the two separate routes, and nothing below |

**Controls.** It finds the 87, the pick at +103 and the two separate routes at 144 by itself. It names the array form because that ties with #dropList and only one term per result is kept.
**Pruning** (last three rows): a term is dropped when its bits plus a hand-made lower bound on what's still missing go over the limit. Terms without names stop at 45 bits. The bound is argued, not proved.
**Left out:** lambdas passed to other functions (loops, helpers with a parameter), `case` with two branches, the byte and arithmetic builtins that take no list, pair or map. The table above covers those by count only.
**Not run:** `let` above 120 bits for the check, or at all for outputs and map together up to 144. Both ran past the 10 to 12 seconds I gave them, and the queue for a slot was too long, so I took the job (`enum/j2.txt`) back.

## Built: nine routes in three contracts
The judge's 6,002 transactions: 0 wrong for all. `--check`: 0 of 10,002 for all but the array forms, whose builtins moves.sh doesn't know. None had the full check. Each cell is price before rounding, bits, steps.

| Route | Shop | Swap | Counter | Why it lost |
|---|---|---|---|---|
| base | 5,934.68, 788, 157 | 6,229.18, 847, 157 | 7,720.39, 975, 250 | |
| `rest-skipped`: the map named by a `case` on #dropList | 5,977.77, 795, 158 | 6,272.26, 854, 158 | 7,763.47, 982, 251 | 7 bits more for 0.9 less run |
| `array-late`: #indexArray for the last step only | 5,963.85, 788, 157 | 6,258.34, 847, 157 | 7,749.55, 975, 250 | same bits, 29 more run |
| `outs-picked`: the pick chooses the outputs | 6,044.27, 805, 159 | 6,338.76, 860, 159 | 7,829.97, 988, 252 | that place never had a #headList to replace |
| `one-walk`: outputs and what follows from one `case` | 6,043.07, 805, 160 | 6,381.56, 867, 160 | 7,872.77, 995, 253 | two more names |
| `tail-named` | 6,043.31, 805, 160 | 6,381.81, 867, 160 | 7,873.02, 995, 253 | the same |
| `rest-refuses`: the fields after the map are the refusal | 6,087.46, 808, 160 | 6,381.95, 867, 160 | 7,873.16, 995, 253 | loses the #headList and names the map |
| `array`: one array for fields 3 and 10 | 6,113.50, 808, 158 | 6,408.00, 864, 158 | 7,899.21, 992, 251 | 17 bits more; needs a third field to pay |
| `opener`: #constrData 8 and `o` | 6,098.07, 805, 168 | 6,436.56, 864, 168 | not built | 17 bits and 11 steps more |
| `number-helper`: `(\ n [#headList [#dropList n t]])` | 6,253.48, 828, 170 | 6,547.97, 884, 170 | 8,039.18, 1,012, 263 | 37 bits more |

Shop's array and helper forms lose 3 bits more than swap's, at the empty strings' alignment.
**Exact, by argument:** each reads the same map and refuses by the same pick. In `rest-refuses` the second choice is the list after the map, which #unValueData and #equalsData refuse.

## What would change it
1. A third field of the transaction read by number: then one array wins about 21 bits (hand count; today it loses 17).
2. A layout that ends on a literal `true`, or takes only the first part of a pair: 2 or 4 bits less than today. Not enough alone for shop (5) or for swap and counter (8).
3. Letting go of the name `t` (16 bits with its lambda), if the outputs' search handed the rest of the fields on. Built before as h16 and in the older counters: the hit then has to eat them, which costs more.
