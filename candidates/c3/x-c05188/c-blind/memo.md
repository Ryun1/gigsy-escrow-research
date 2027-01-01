# The counter, designed blind

Best: `E5.src`, about 8,096 (1,002 bits, 280 steps). It does not beat 7,720. Every program here is exact on the quick check (10,002 cases, 0 wrong).
All prices are from `check.sh` unless marked "counted".

## Ten ways to see it
1. Two walks as one: "find the record whose first field is this". An input starts with its reference, an output with its address.
2. The end of a list does the last check: an empty list hands back the function that checks value and count.
3. A value only one match can consume: the first match gives a function its arguments, a second match gives it the wrong ones.
4. The program is a waiting function: `[O [O M]]` has no lambda for the context.
5. A stream of arguments: an opener passes on "first field, the rest", so the key and the lists reach the function that needs them without names.
6. Unused arguments are cheap: a skipped argument is one lambda (4 bits and a step), a `headList` is 19 bits.
7. The spend check is the search: no other use has an output reference as its first field.
8. The opening of the next loop is the answer of the last one: what the input search calls when it matches is itself "open this, then search the outputs".
9. The one-redeemer test picks a list's head, so it replaces a `headList` that was needed anyway.
10. The next output compared with one built from ours.

## Layouts
| layout | price | bits, steps | what makes it dear |
|---|---|---|---|
| A1: right fold, the tail's answer must be empty before a match counts | 9,309 | 1,107, 348 | walks every input and output, names everything |
| C1: left fold, each match is applied to a waiting function; openings written out | 9,689 | 1,234, 292 | seven openings in full |
| E1: C1 with a shared opener and arguments as a stream | 8,801 | 1,040, 333 | still reads the second input after finding ours |
| E2: E1, the opener fed straight from `case` on a list | 8,498 | 1,013, 317 | same |
| E3: stop at the first match, then search the rest with the value check as the end | 8,319 | 1,053, 274 | the search passes itself at three calls |
| E4: E3 with the continuation outside the loop | 8,228 | 1,025, 280 | the two numbers are opened in a nest |
| **E5: E4 with one small function reading both numbers** | **8,096** | 1,002, 280 | see below |
| E6: E5 with one knot for all three searches | 8,122 | 1,018, 271 | 16 bits more for 9 steps fewer |
| E7: E5 with the one-redeemer test on the value | 8,096 | 1,002, 280 | an exact tie |
| E8: E5 with `sndPair` in the opener | 8,161 | 999, 280 | 3 bits fewer, but 12 lovelace more at each of 9 openings |
| Two separate loops, one for inputs and one for outputs | about 8,750 (counted from E2) | +134 bits | the second loop costs more than the steps it saves |
| Datum compared with one built from ours | about 8,450 (counted from E5) | +60 bits | `constrData`, `mkCons`, `iData`, `addInteger` and an empty list are 133 bits, plus another `equalsData` |
| One-redeemer test at the end of the walk | about 8,200 (counted from E5) | +21 bits | naming the rest of the map costs more than `chooseList` |

## Where E5's price goes (bits and steps, builtin runs left out)
- Search: 2,000. Opener: 1,060. Outputs and the one-redeemer test: 1,080. Value and number checks: 1,150.
- `equalsData` runs four times, 417 in all. I found no way to do with fewer.
- 1,002 bits is 3 over the next byte step (999). I found no 3 bits.

## Why E5 is exact
- No output at our address: the end of the list gives back a function that never gets all its arguments, so the result isn't unit.
- A second output there: the value check gets a Data where it needs a list, and fails.
- Another use: its first field is never an input's reference, and what follows is a list where the opener needs Data.
- Another script: `chooseList` gives the rest of the outputs' list instead of its head, and `unListData` fails.
- An input locked with a datum hash works: the number is read from the script info, not from the input.

`hostile.py` runs 168 hand-made transactions against the reference program (hash-locked input, 0 to 3 own outputs in either order, numbers past 64 bits, two and three redeemers, certificates, votes, proposals): 0 different for A1, C1, E2, E3, E5, E6 and E7. E1, E4 and E8 had the quick check only.

## Not checked
The judge itself, and the budget with very many inputs or outputs. The three counted prices are estimates by hand.

`t.sh` gives price and steps, `tree.py` the cost of every part, `prof.py` is their helper.
