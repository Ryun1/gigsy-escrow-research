# H14, H15, H16 on the shop and the swap (agent pay, session 398a15, 30 December 2026)

**No find; nothing went to keep.sh.** Shop stays 5,934.713 (788 bits, 157 steps; 783 bits needed), swap 6,229.178 (847, 157; 839 needed). All three ideas cost bits, and the counts show why.
`mk.py` writes every program, `p.sh` prices and checks, `steps.py` gives bits and steps. Prices, bits and steps in the tables are measured. "Exact" files: 0 wrong of 10,002 on `--check` and exact by argument; none had the full check.
Prices compared across byte lines mislead: 44 a byte is in them.

## H14: open datum and output in step. Dead
| File | Shop: price, bits, steps | Swap: price, bits, steps | Idea |
|---|---|---|---|
| base | 5,934.68, 788, 157 | 6,229.18, 847, 157 | present |
| h14b | 6,087.46, 808, 160 | 6,381.95, 867, 160 | output opened with the datum's fields as its continuation, `[o [o F d]]`, opened once |
| h14g | 6,155.90, 808, 169 | 6,381.95, 867, 160 | the same with the swap's loop |
| h14d | 6,145.51, 808, 167.5 | 6,381.95, 867, 160 | datum opened inside the test, again for every output |
| h14c | 6,235.42, 803, 184.5 | 6,381.95, 865, 160 | one chain opens info, option, datum and output, again for every output |
| h14f | 6,279.42, 808, 184.5 | 6,381.95, 867, 160 | the same, output first |
| h14a | 6,189.51, 816, 167.5 | 6,381.95, 871, 160 | first fields compared inside, the datum's rest handed to the amount test |
| h14e | 6,275.06, 828, 173.5 | 6,490.72, 887, 163 | the test opens both, the loop holds the unopened output |

**Why.** `case` always hands over first field and rest, so between the two addresses lies a list. #equalsData can't step over it, so both addresses keep their names (16 bits each). Opening the datum later needs it in hand: `[o F d]` is 32 bits, against 16 for the opening it replaces, plus a lambda: +20. Handing on the rest saves nothing, because both amount tests use it inside an expression.
**What would change it:** an equality that takes its two values with a list between them, or an opener that hands over the first field only and costs nothing extra.

## H15: one answer instead of two joined by `false`. Dead, by 1 bit
| File | Shop | Swap | Idea |
|---|---|---|---|
| **h15a** | 6,103.51, 790, 174 | **6,273.18, 848, 157** | `[#equalsData a (case ENOUGH inp m)]`; `inp`, the transaction's inputs, is a list and never an address |
| h15b | 6,103.51, 790, 174 | 6,273.18, 848, 157 | the same from the other side |
| h15f | 6,114.15, 820, 157.5 | 6,449.18, 882, 157 | no `false`, each test with its own miss |
| h15e | 6,800.39, 920, 174 | 7,081.03, 982, 172 | the counter's 7,756 trick, kept exact: the search stops at the address, a caller tests the amount and searches again from the rest |
| UNSAFE-h15c | 6,017.04, 796, 161.5 | 6,273.18, 854, 157 | the amount is 0 for another address. Hole: a price of 0 or less opens for anyone (the described datum has it above 0) |
| UNSAFE-h15d | refuses a scored transaction, 877 | 6,765.60, 932, 162 | address picked by `(case D [#ifThenElse ENOUGH])`. Hole: too little picks a list, #equalsData fails and a later good output is never seen |

**Why.** Every way to use one bool inside the other is a two-branch `case` (7 bits) and one more leaf. `false` is 11 bits, the least a leaf that goes on can cost: a variable is 12, a builtin 11, a number 18. `unit` (10) and `error` (4) both end the search. So 18 is the floor, a name is 19, and a builtin in that place only ties. [#ifThenElse TEST] is 19 with both answers already waiting.
A pick from a list can't miss: no builtin takes both an element and a list, so the tail always fails instead of going on.
In the shop it also reads the amount of every output: 17 steps and an unValueData on the one of two transactions with a miss.
**The value-returning search** saves on the counter because the first match decides. Here a first payment that's too small must not, so the caller needs a second way back into the search: at least 28 bits against the 18 of the join (hand count; h15e is a clumsy build of it). The redeemers check behind the loop is h16a.

## H16: the redeemers check ends the loop. Dead, by 13 bits or more
| File | Shop | Swap | Idea |
|---|---|---|---|
| UNSAFE-nocheck | 5,240.92, 685, 143 | 5,579.42, 744, 143 | no check at all, only to price it: 103 bits and 14 steps |
| h16a | 6,054.76, 801, 160.5 | 6,338.87, 860, 159 | the hit returns the pick, which takes `unit` or a leftover [] waiting outside the loop |
| h16b | 6,033.75, 802, 158 | 6,328.24, 861, 158 | the hit is `(case TAIL error unit)` |
| h16e | 6,044.37, 805, 159 | 6,338.87, 860, 159 | the pick takes info from its one-element list |
| h16f | 6,044.27, 805, 159 | 6,338.76, 860, 159 | the pick takes the outputs from the transaction's fields |
| h16g | 6,336.02, 846, 171 | 6,653.74, 908, 168 | a hit walks on over the redeemers' tail; the list's end returns what waits: `unit` after a hit, else a function, which isn't a yes |
| UNSAFE-h16d | 6,000.13, 796, 159.5 | 6,284.24, 851, 158 | a hit falls back to the tail, an empty list gives `unit`. Hole: opens when no output is good. Dearer than the present program all the same |

**Why.** Getting the redeemers map out is 87 bits whatever follows. Seeing its tail is 10 more (`case` and a lambda). What's left of the present check is 6 bits: #chooseList and a `case` (25) minus the #headList they replace (19). So H16 could save at most 6 bits, and the swap needs 8. In the shop 5 would do, but nothing found takes the tail for 1 bit: the cheapest builtin on it is 15, a name 16.
Outside a #headList the pick always costs 29 bits, less one lambda or so: h16a, h16e and h16f are all +13 to +17 for that reason.
Field 9 through a list already walked: the outputs' path (field 2) and the redeemers' path share only the name `t`; splitting the walk to share it needs two more names (about 20 bits more, hand count).
**What would change it:** a way to the redeemers without the constant 8, or without #unMapData.

## How the exact files refuse
- **Two redeemers.** h14, h15: the pick gives the value's tail, a list, and #unValueData fails (in h15 at the first output). h16a: the pick gives [], which isn't `unit`. h16b: `error`. h16e, h16f: a list where unConstrData or unListData wants Data. h16g: the tail's first entry is a pair, and unConstrData fails.
- **Wrong staking part.** The whole address goes through #equalsData in all of them.
- **One coin too few.** The comparison is false: a miss, and the search goes on.
- **A payment split over two outputs.** Each output is tested alone and nothing is carried over: two misses, then the empty list fails (h16g: returns a function).
- **Nothing but a spend.** All drop the purpose's fields by its own tag, as the present programs do.

## Not checked
No machine search ran from these programs. `polish.sh` (moves.sh, 40 s on nine of them) waited 12 minutes for a slot and was cancelled, never started. The verdicts rest on the counts and the prices.
No full check, as nothing is cheaper. Budget (`bud.py`): only swap h15a and h14c. 440 outputs to others take 20.5% and 16.3% of cpu, 1,240 tokens three times 7.5%. One redeemer means one lock, so there are no batches.
