# One real bit (session c05188, onebit, 31 December 2026)

**No find.** No exchange, alone or in sums of three, fits swap, time-lock or shop. Every place I looked at needs a lambda or a name that isn't there. This is an argument over the layouts we know, not a proof.
"Measured" is `check.sh` (0 wrong of 10,002 for each file here); "counted" is by hand. No full check and no batch.py: nothing got under a price.

## 1. Bits from ten counts
Every leaf brings one application with it, except where a `case` takes its place. So for any program:

**bits = 16 names read + 15 builtins + 15 bools + 14 units + 22 numbers + 8 errors + 4 forces + 4 lambdas + 2 one-branch cases - 1 two-branch cases - 4**, and 24 for the header. Each branch past the second is 3 less.

`model.py FILE.src` counts it. It gives the real bits on swap, time-lock and owner (seven programs); the shop has 26 bits of string filling on top. It can't read the secret (no sha2_256 in lab/uplc.py).
Steps, for a part that runs once: 2 for a name, a bool or an unforced builtin (itself and its application), 1 for a lambda or force, 0 for a one-branch case, -1 for a second branch.

What it says:
- **An odd change needs an odd change in (builtins + bools + two-branch cases).** Names, lambdas, units, numbers, forces and one-branch cases are all even.
- Swap wins with one lambda less, even if two applications become one-branch cases for it (0 bits, -6.92). Time-lock wins with one lambda less and up to four such cases.
- A helper with one parameter pays only if its pattern (without the argument) has w bits with w(n-1) > 24 + 16n: over 56 bits for two uses, 36 for three, 29 for four, 26 for five. By this count the swap has nothing for a second value helper beside its opener, one of the classes synth-pay didn't run. A helper of three openings beside the opener loses too: that chain is needed once.

## 2. Exchanges of -1 to -3 bits, for any contract
Run is in lovelace, the part running once. "Undo" of a row has the signs turned.

| Bits | Run | From | To | Where it can apply |
|---|---|---|---|---|
| -1 | +7.84 | `(case L (\ a r .. [#headList r]))`, a named by the case | L named twice: `[#headList L]` and `(case L (\ _ #headList))` | swap 848 to 847: this is the known pair |
| -1 | +7.73 | the same, the second reading a tail | #tailList | nowhere now |
| -1 | 0 and the builtin | a name read | an unforced builtin | no place found |
| -1 | 0 | a bool as an answer | `unit` | only under a one-branch case; two branches on a unit fail |
| -1 | 0 | a value in hand | `false` | swap-empty-miss, h15a: 848 back to 847 |
| -1 | -6.92 | two applications | a second branch, same leaves | no place found |
| -2 | 0 | `(case X f)` | `[f X]` | f must want one value, not head and tail |
| -2 | -10.36 | `[#sndPair P]` | `(case P #dropList)` | used up |
| -2 | +6.92 | a number written once, 22 | the same number named by a lambda, 20 | the tags 0 and 1 only; ours are 7 and 8 |
| -3 | +12.08 | `(case P (\ t _ t))` | `[#fstPair P]` | no tag is read |
| -3 | -6.92 | `[(case X f) y]` | `(case X f y)` | y must be needed only when X is empty. The loop's `[(case r s) s]` has the shape, but s must reach the next round |

Sums of two or three (`sums.py`, `sums.out`: 232 lines; it adds, it doesn't know whether the parts fit together). Those that would matter:
| Bits | Run | Parts |
|---|---|---|
| -2 | -0.91 | a tail by case put back to #tailList (-7), a record opened by two cases (+5) |
| 0 | -1.72 | a refusal turned so that false is good (-5), a record opened by two cases (+5) |
| 0 | -4.02 | #ifThenElse picks a head in place of an `error` refusal (-5), two cases (+5) |
| +1 | -8.64 | a lambda less (-4), two cases (+5) |
| +1 | -8.76 | a head named by a case that's there (+1), a #tailList in place of a #dropList by tag (0) |
**Test for a new layout: if it still holds a tail by case, or an `error` branch, the first three give a win where a whole lovelace is missing.** The best programs hold neither (counts: no `error` in any), which is why pairs of small changes find nothing.

`solve.py`, `solve.out`: for each start, which trades of the counts would win.

## 3. Built and measured
| File | Bits | Price | Change | Why it lost |
|---|---|---|---|---|
| swap-info-arg | 847 | 6,229.29 | info goes in as an argument, `[o.. (case i (\ _ #headList))]`, no leftover [] | a tie in bits and steps; #headList for #tailList is +0.107 |
| swap-empty-miss | 848 | 6,273.28 | a leftover [] is the answer for a wrong address: [] and true both pick the second branch | a name is a bit more than `false` |
| swap-three-cases | 855 | 6,264.42 | the amount named by a third case | +7, -0.92 on swap-848: its [] needs a lambda |
| swap-rest-is-answer | 865 | 6,437.34 | the test gives the rest of the outputs, one `[s s]`, a hit gives unit, so the loop ends in a function | throwing that function away costs 18 |
| swap-null-end | 888 | 6,505.58 | the amount's leftover [] read by #nullList as "true" | a miss must turn the [] into `false`: +19 |
| tl-twice-drop | 695 | 5,004.65 | context opened twice, rest through #dropList | +2, +0.92 on t-context-twice |
| tl-pair | 698 | 5,051.04 | the open context named | +5, +3.3 on t-context-twice (same as signers/) |
| tl-list | 703 | 5,001.76 | the context's field list named: tx its head, info through `(case f (\ _ g))` | +4, +6.1; same price as t-fields-named, another place |
| tl-datum-list | 703 | 5,001.76 | t-fields-named, built again | |
| tl-opens-case | 706 | 5,038.73 | the time named by a case | +7, -0.92: the [] needs `\ _` |
| tl-drop-difference | 716 | 263,329.60 | too early drops the signers' field: `[#dropList (opens - start) FIELDS]`. No later field is a list holding the owner, so it's exact | +17 bits, and **#dropList costs by the size of the number, negative too** (1,957 cpu a unit): never feed it a difference of times or amounts |

## 4. Why each start stays where it is
**swap-848 (needs -1 at up to +7.6).** The known way back costs 7.84. The others in the table need a second branch, a `false` or a tail by case it doesn't have.
- One lambda less would do. Of its 22, six only throw away. Three take the [] of the opened records; one of these goes by handing info in as an argument, and that needs a lambda itself (swap-info-arg). One takes the inputs: the name could serve as "never an address" for `false`, but that saves nothing, as the lambda stays (h15a, 848). One takes the redeemers' first entry, one the reference inputs: a case that skips an element is already the cheapest way there.
- The join of the two tests needs a leaf that means "miss". The least is 15 (`false`, a builtin); `unit` (14) can't go under two branches and `error` (8) stops the search.
- "One redeemer" could end the test as a bool, `(case MAP (\ _ #nullList))`, 2 bits less than the pick. But it has to sit where the good path gives its last `true`, and that place is the amount's comparison.

**Swap by a whole byte (-8 at up to +43.8).** The rate is 5.5 lovelace a bit; the one exchange with a place, -1 for 7.84, is dearer and used once already.

**time-lock 4,996 (up to +4 for -0.65).** The nearest is +3 for -7.84: `(case r9 (\ opens K))` where K takes the leftover [] by itself. Tried for K: #headList, #tailList and #dropList (they'd get [] and not the signers), #chooseList (`[#chooseList [] SIGNERS ..]` gives the signers but wants one more argument), #mkCons, #nullList, the loop. Each needs a lambda after all: +7 for -0.92.

**time-lock-704 (needs -1 at up to +0.9).** -2 for -0.91 is the sum it was made from the wrong way round: it needs a tail by case, and there's none.

**t-context-twice, 693 (up to +2 for -8.75).** Same program and price as tl-fA.
- Swap's exchange (+1, -7.84) needs a list read once by its head and once by its second element. Here the datum's list is already opened that way; undone, it is t-context-twice-fields (697). The context is read as a pair and by its tail, tx's fields by one drop. So it has no place, and alone it would still miss by 0.9.
- With a #tailList for the datum's #dropList it would be +1, -8.76: a win by 0.01. A tail gives [owner, opens] only if something stands in front of them, and nothing does.
- A lambda less and two cases: +1, -8.64: misses by 0.1.

**t-fields-named, 703 (0 bits for -6.8).** It is best-4996 with swap's exchange undone and the #dropList saved (-21, then +25). Doing the exchange again brings back the 699.

**shop (783 bits for up to +43).** Its real bits must fall by about 2 or 3, with the strings best placed; 786 is the least known (arch/stack, 570 orders). At 14 lovelace a bit even swap's exchange would pay, twice or three times. It has no place: the shop reads no list by both head and second element. The datum and the output come from the opener already named, and the transaction's list is read at places 1 and 8.

## 5. What would have to change
- Any builtin or value that takes an empty list and gives back a function or nothing, for 3 bits or less: wins time-lock (`opens` by case).
- A lambda less anywhere in swap or time-lock.
- A layout for time-lock or swap at 5 bits less that still opens a tag-0 record by the tag: two cases then buy 1.72.

## Not checked
The sums weren't fitted to the programs by machine, only read against them. Shop was only counted. The secret, counter, escrow and two-of-three were not gone through.
