# P1: the amount read another way, shop and swap (session 9f68e4, 31 December 2026)

**No find; nothing went to keep.sh.** Shop stays 5,934.71 (788 bits), swap 6,229.18 (847). Every item on the list is settled by a build, a count or a run, except the runs named under "Not checked".
`variants.py` holds the programs, `mk.py [WORD..]` writes them to `v/`, prices them on the judge's machine and runs `moves.sh --check`. `facts.py` asks the judge's machine what `case` and the rare builtins do. "0 wrong" is of 10,002; the builtins moves.sh doesn't know (marked J) ran on 860 of the judge's cases on his machine instead. None had the full check.

**The distance, measured rightly.** The shop's empty strings start on a whole byte, so its printed 788 bits hold 3 that alignment wastes. At the best alignment it's 785, and the next byte needs 783. So the shop is 2 bits away, with 44 to run; the swap is 8 away.

## Variants (price before rounding, bits, run)
Base: shop 5,934.68, 788, 1,490.7; swap 6,229.18, 847, 1,477.2.

| Item, file | Shop | Swap | The part to blame |
|---|---|---|---|
| 2 `2-walk`: ADA as the first entry, twice | 5,991.33, 799, 1,503.3 | (no fixed place) | two #headList and two `case`: 95 bits against 81 for #lookupCoin with #unValueData, and dearer to run as well |
| 2 `2-walk-op`, `2-walk-help`: with a helper | 6,144.10, 821; 6,315.18, 835 | | three uses don't pay for a name |
| 2 `UNSAFE-2-contains` J: valueContains, amount written into the same value | 6,205.04, 822, 1,585.0 | 6,548.67, 883, 1,576.7 | the value is named and #insertCoin comes on top: 36 bits |
| 2 `UNSAFE-2-contains-empty`, `-once` (built before the loop), `-scale` (0 times the value) J | 6,288.72; 6,441.49; 6,469.65 | 6,670.75; 6,779.52; 6,839.51 | an empty Value costs more than the name |
| 2 `UNSAFE-2-equal` J: ends in one fixed Value | 6,480.38, 854 | 6,897.70, 913 | only true for the exact amount |
| 3 `3-n-list`: `q n l`, two uses; one use | 6,515.02, 864; 6,349.00, 848 | 6,809.51, 920; 6,643.49, 907 | a number is 18 bits, a call 38 + its list; element 1 is 25 by `case` |
| 3 `3-n-record`: `q n x` for every field | 7,844.77, 1,049 | 8,415.45, 1,135 | the opener gives two values for 16, this one for 38 |
| 3 `3-oo`: `z k = o (o k)` | 6,129.00, 812 | 6,423.49, 871 | saves 32, costs 56 |
| 4 `4-choose-id`: the test chooses the next list, a hit chooses `constr 1` | 6,152.23, 823 | 6,432.87, 879 | below |
| 4 `4-fold`: the rest's answer is a value; `-bool` | 6,726.36, 843; 6,108.23, 815 | 6,996.62, 898; 6,425.95, 877 | reads every output; the end of the list needs a value |
| 5 `UNSAFE-5-drop`: #dropList of price less coin | 6,259.99, 832 | not built | 44 bits more, and the hole below |
| 5 `5-slice` J: #sliceByteString instead | 6,759.96, 927 | not built | cost doesn't grow with the number, but needs a string and an equality |
| 6 `6-pick`: H15a again | 6,103.51, 790 | **6,273.18, 848** | a name is 1 bit more than `false` |
| 6 `6-rebuild`: datum rebuilt from the output's address | 6,917.60, 912 | 7,028.50, 971 | three builtins to build it |
| 6 `UNSAFE-6-slice` J: the seller's bytes cut when it's too little | 8,227.49, 848 | 7,762.47, 908 | #serialiseData |
| 6 `UNSAFE-6-key`, `-zero` | 6,279.51, 819; 6,017.04, 796 | 6,273.18, 855 | 18 is the least join |
| 7 `7-join-leftover`: [] for `false` | **5,934.79, 786** | 6,273.28, 848 | 1 bit; free in the shop, where alignment wasted it |
| 7 `7-join-true`: control | 5,934.79, 786 | 6,229.28, 847 | |
| 7 `7-z-shared`: both misses and the hit share `[z z]` | 6,248.15, 830 | 6,576.26, 891 | below; control `7-z-base` 5,965.84 and 6,293.95 |
| 8 `8-after`: the fields after the redeemers, or [] | 6,247.15, 834 | 6,541.64, 893 | the hit must open a list and drop two values |
| 8 `8-tail-pick` | 6,044.27, 805 | 6,338.76, 860 | no #headList there to replace |
| 8 `UNSAFE-8-null` | 5,875.72, 787; opens 1,482 wrongly | 6,107.52, 845; 1,409 | the hole below |

**Holes.** `2-contains`: #valueContains fails on a negative amount, where the organiser's opens (the described datum is above 0). `6-key`, `6-zero`: an amount of 0 or less opens for any address. `6-slice`: an address whose bytes are the end of the seller's. `5-drop`: #dropList costs by the size of the number, negative too, so 5.1 ADA off in either direction is over the budget: a big overpayment is refused, and so is a good payment after a small one. `8-null`: two redeemers.

## Counts
**The join (items 4, 6 and 7, and the counter's shared branch).** Two tests with one miss cost `(case T1 X T2)`: 7 bits and X.

| X | Bits | |
|---|---|---|
| error | 4 | ends the search |
| unit | 10 | refused: "Case on unit requires exactly 1 branch, but 2 provided". Built, `7-join-unit` |
| `true`, `false` | 11 | today |
| a leftover [] or any name | 12 | |
| `constr 0`, a number | 13, 18 | |

So 18 is the floor while hit and miss are two branches. The counter's trick needs one shared branch, and there hit and miss go to the same place. Here a hit ends. `(case (case T1 r (case T2 r X)) [s s])` is 72 bits and X, against 81 today, so X, a value that ends the search in unit when `[s s]` gets it, may have 8. The cheapest that works is 26 (`constr 0` with the leftover []), and the list's end then has to take a value for 15 more.
**[] as the hit's list** can't work: the last output's rest is [] too, so "nobody paid" would open.
**`case` on a list takes two branches at most** on the judge's machine, so "list or number 2" is refused (`4-choose-int`, `-constr`).
**A loop of our own over the value (swap)**: one search is over 130 bits by hand, twice over, against 77 for #lookupCoin with both #unBData. Not built.
**unionValue**: nothing says whether an amount is under 0 except #lookupCoin and a comparison again. Not built.
**Helpers of any shape** (`mine.py`): every pair of subterms compared, up to 3 parameters. The best helper left in the present shop costs 22 bits net, in the swap 28. Control: with its opener written out everywhere, the swap gives the opener back at exactly 290 bits.

## field9's parts
| Part | Why it can't win here |
|---|---|
| #nullList for a literal `true` | The only literal belongs to a wrong address. There it opens with two redeemers, and the right address has no check at all. A layout needs a hit that rests on a literal `true`; ours rests on the comparison, and joining the two costs 130 |
| the pick on (tag, fields) | gives a number worth 6 bits at each #dropList for 50 and a name. Now in the search (`--pair`) |
| the fields after the map, or what waits | as a test 129 bits at least, against 117 for #tailList with `error` |
| the pick on element 1 | was in the search already (it picks from any list it can compute) |
| leftover [] for `false` | now in the search (`--left`). At the best alignment, which the search assumes, it's always 1 bit dearer than `false` |

## The search
`loopdp/` is a copy of synth-pay's tool, its four controls found again (`control.log`). `loopdp2/` adds `--left` and `--pair`; `control2.log` has 7 of 7 programs found, `shop-h5-false` at 5,934.79 and `swap-h5-false` at 6,273.28 among them.

| Set | Result |
|---|---|
| swap, a value helper of chain 3 plus an opener of chain 2 | **done: 10 of 10 parts, 7,987 sets, nothing at or under 6,229.1** |
| the changed search, no helper: `--pair` and `--left --pair`, both contracts | nothing under 5,934.6 or 6,229.1 |
| the changed search with one opener of chain 2, `--pair` or `--left` | the controls look up to 5,935 and 6,229.2 (6,273.4 for the swap's `--left`); the cheapest they find is 5,934.68 and 5,934.79, 6,229.18 and 6,273.28 |

## Not checked
- **Two value helpers, shop and swap: 0 of 12 parts here** (f4d10f did 3 of the shop's 6). **One value helper plus an opener of chain 3 through several records: 0 of 12.** The computer slept from about 01:00 UTC and woke for some three minutes in twenty, so I stopped the sweep. Every run left is in `left-to-run.txt`. To go on: move the file `stop` away, then `./sweep.sh list.txt sweep.log loopdp` (a turn is 5 minutes at most, about 2 runs).
- The changed search with value helpers or longer openers: not run (24 lines of `list2-full.txt`). By the counts above `--left` is always a bit dearer than `false`, and `--pair` pays at least 50 bits for a number worth 6 a use. That's by hand.
- The field9 parts #nullList and "the fields after the map" aren't in the search. They're ruled out by the counts and the builds above.
- No near miss was polished with moves.sh. No full check, as nothing is cheaper.
- The bounds and counts are argued, not proved.

## What would have to change
1. Shop: 2 real bits at the best alignment, with up to 44 to run (about 6 steps). Look at real bits less the waste in front of the strings (`law/waste.py`), not at printed bits: `7-join-leftover` (786, no waste before the first string) is the better start than the 788.
2. A hit that rests on a literal `true`: then the redeemers check is 2 bits less and runs only once. That would be the shop's byte.
3. A two-way answer cheaper than `false` (11 bits) that `case` with two branches takes.

