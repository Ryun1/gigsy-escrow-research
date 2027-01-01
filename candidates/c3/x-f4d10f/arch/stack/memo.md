# Programs without names (session f4d10f, arch/stack, 30 December 2026)

**No new best.** Shop 5,934.68, swap 6,229.18 and time-lock 4,995.64 stand. Every file below has 0 wrong of 10,002 on `--check`; none was handed in to keep.sh, as none is cheaper.
`gen_tl.py`, `gen_pay.py` and `orders.py` write the programs, `chk.sh NAME FILE..` prices them.

## The rule
A step is 6.92, a bit 5.5. A value read once and named costs 16 bits and 2 steps.

| Situation | Write | Against naming it |
|---|---|---|
| last thing done is a function on it, `(\ x [f x])` | `f` | -20 bits, -3 steps |
| a list whose tail goes to the function that comes next | `(case L (\ a (case T f)))` | -20 bits, -4 steps |
| first of a waiting list, after a test | `(case T #headList)` | -20 bits |
| two waiting values, one wanted | `[#ifThenElse T]` 19 bits, `(case MAP (\ _ #chooseList))` 29 and MAP | pays only in place of a #headList |
| on top but not wanted | `\ _` | 4 bits, 1 step each |
| wanted, but one place too deep | a swap, `(\ f a b [f b a])`: 64 bits with its binding, 16 a use | a use costs what the name costs, so it never pays |
| needed inside an expression, `(\ x [f [g x]])` | nothing: a composing function costs 16 or more a use | never pays |
| only opened, `(\ l (case l K))`, 22 bits | `[q K]`, q = `(\ k l (case l k))`, 46 bits bound | 6 bits a use, so from 8 uses |

**When a name can go:** only when the value is the last argument of what the function returns. The result then meets the next waiting value, so it must be a function itself. Only #ifThenElse, #chooseList and #chooseUnit (and a `case` on a bool) return one; #equalsData, #unIData and the rest return a constant, which fails on the next value. So each function can swallow about one value without a name. The address is compared (bool) and the amount too, and so both keep their names in the shop and the swap. The current best programs already use every such place I found.

## Loops tried
| Loop | Shop: price, bits | Swap: price, bits | Why |
|---|---|---|---|
| present (`*-base`) | 5,934.68, 788 | 6,229.18, 847 | |
| counter's search, one test (`*-z1`): `(\ z l (case l [o (\ a v (case TEST [z z] (\ _ unit)))]))` | 5,965.84, 791 | 6,293.95, 849 | 2 bits more before padding: r and s lose their names (-20 with their lambdas), but l, the second z and the hit's `\ _` cost 22. 31 more to run on the shop |
| the same with two misses as in the counter (`*-z2`) | 6,090.92, 815 | 6,381.95, 870 | a second `(\ _ [z z])` is 32 bits, against 18 for `(case EQ false ..)` |
| "try the rest" as one function for both misses and the start (`*-m`) | 6,013.30, 792 | 6,314.72, 854 | 7 bits more: 62 for the function, 18 for a hit that eats two values |
| **the opener hands its own action on** (`*-self`), `(\ k x [(case .. k) k])` | 6,028.15, 789 | 6,312.26, **847** | recursion for free (-36), but +16 in the opener and 5 more `\ _` (+20): level in bits, about 12 steps more |
| leftover [] eaten by the hit (`shop-late`) | 5,978.68, 792 | not measured | the lambdas only move |

On the counter the search pays because one function is used several times and its hit runs an action. In the shop and the swap it's used once and a hit is `unit`.
A miss leaves only the rest of the list, `case` with one branch has no answer for [], so no hit fails on every path (z1, z2).
`moves.sh` for about 28 s each on the shop: z1 went to 5,945.07 (789 bits), m to 5,977.77, self nowhere.

## Orders
`orders.py` prices by formula: 270 shops, 180 swaps, 120 time-locks (loop, order of the tests, place of the one-redeemer pick, place of the datum, ways to reach the context). Smallest: **shop 786** (needs 783), **swap 847** (needs 839), **time-lock 693** (needs 695). The 14 smallest of each were priced.
- Shop 786 is `(case (case LT EQ false) ..)`, 6,022: the amount is read for every output. Opening the datum first costs more in both.

## Time-lock: 695 reached, but 8 lovelace short
695 bits is the right target. **`tl-fA.src`: 693 bits, 5,003.74.** The context is opened twice and nothing in it is named: `[g [#unConstrData c]]` is the transaction, `[g (case [#unConstrData c] (\ _ #tailList))]` the purpose. 6 bits less, a byte saved (44), 52.1 more to run.

| File | Price | Bits | Context |
|---|---|---|---|
| `tl-fD` (present) | 4,995.64 | 699 | transaction and rest named |
| `tl-fB` | 5,001.76 | 703 | fields named once: #headList, and `(case fs (\ _ g))` |
| `tl-fA`, `tl-wA` | 5,003.74 | 693 | opened twice |
| `tl-fE`, `tl-wE` | 5,004.65 | 695 | as A, the purpose by the tag |
| `out/time-lock-04` | 5,024.51 | 695 | as A, with the counter's loop |
| `tl-fC` | 5,051.04 | 698 | the opened pair named |
f: the time test hands back #headList for the signers. w: a hit hands back #headList for the deadline. The same price each time.
To win, A needs 8.1 to run off (a step and a bit) for at most 2 bits. `moves.sh` found nothing from fA (47 s), wA and wE (25 s); from fB it went back to the present program. `batch.py` on tl-fA: "batches: none", at most 66% of cpu.
Exact by the same argument as the present one: the purpose and datum are read the same way, only the context is opened a second time.

## For other contracts
- **Self-passing opener**: 36 bits less for each loop over records, 16 more once, 4 more for every other opening, and about 2 steps an opening. Counted, not built: it can win bits only with two or more separate loops over records.
- **Open twice instead of naming**: where a `case` names two values that are each used once, a second opening saves 6 bits for 7 to 8 steps' worth. Useful when a byte is 1 to 6 bits away and there's run to spare.
