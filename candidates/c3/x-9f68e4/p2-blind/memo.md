# P2, blind designer: swap and shop (31 December 2026)

**Verdict: no find.** Best exact programs by `--check` (0 of 10,002 wrong each):
- swap `g-a.src` 6,320.40 (862 bits): 91.2 above the best, two bytes and 3 of run.
- shop `h-align.src` 6,000.13 (799 bits): 65.4 above the best, one byte and 21 of run.

`--check` is the only correctness test I ran. Nothing beat the best, so no keep.sh.

## The structure I ended at
- **Opener** `E = \k h. (case (case [#unConstrData h] #dropList) k)`. The record's tag is the drop count: a spend's tag 1 drops its reference. `k` gets the first field and the rest.
- **`E` never mentions the list the record came from.** `(case list [E k])` leaves the list's tail on the stack for `k` to pick up.
- **Openers nest without a name between them**: `[E [E [E k]]]` goes sinfo, option, datum.
- **The program is `[E [E k]]`**, an opener still waiting for the context, so there's no `\ctx`.
- **Second field** is `(case l (\_ #headList))`: the builtin eats the tail off the stack.
- **Loop**: `(case t [f f])` with no nil branch, so running out of outputs fails.

## Variants (all exact by --check)
| File | Structure | Price | Bits | What's to blame |
|---|---|---|---|---|
| s1 (swap) | opener on list heads; one list choice ends the search: the outputs again, or the redeemers' tail, whose nil gives unit | 7,062.98 | 975 | opening ctx apart (41 bits), dummy argument for the loop, every step named |
| s1b | s1 + tag as drop count | 6,894.81 | 954 | same |
| s2 | opener with a waiting function, tail passed by name | 6,946.95 | 942 | 52 bits to pass the tail (by hand) |
| s3 | s2, tail left on the stack, no `\ctx` | 6,472.78 | 882 | two ways into the info list |
| s4 | s3, outputs and redeemers from one list | 6,429.98 | 875 | |
| s5 | s4, opener hands over two fields and the rest | 6,535.62 | 871 | +71 bits in the opener, more steps on each of 6 openings |
| **g-a** | s4 + `(\_ #headList)` (found by moves.sh) | **6,320.40** | 862 | see "What's left" |
| g-b, g-n | name / amount both read from the last list; g-n: the datum's openers make the function that waits for an output | 6,328.24 | 861 | one bit less, no byte |
| g-r | loop hands back the redeemers' tail, caller decides | 6,320.40 | 862 | tie |
| h-a (shop) | g-a's structure, datum opened in the loop | 6,241.61 | 802 | datum opened again for the second output |
| h-b, h-c, h-c2 | datum opened once; loop passes itself last on the stack; address first | 6,070.42, 6,060.03, 6,033.75 | 802 | |
| h-n | datum's openers make the waiting function | 6,033.75 | 802 | tie |
| h-k, h-kn | opener hands each function to itself, no name for the loop | 6,127.22 | 803 | saves 36 bits, pays 16 in the opener and 20 in unused lambdas |
| h-w | walker eats rest and loop off the stack | 6,068.37 | 806 | walker 62 bits |
| h-v | loop eats the list itself | 6,064.90 | 805 | 22 bits to open the list by name |
| **h-align** | loop hands back the redeemers' tail; best of 144 orders | **6,000.13** | 799 | the 3 bits are padding at the empty bytestrings, not structure |

## Why nothing but a spend opens it (by reading, not a separate test)
The third context field is opened with its tag as drop count, and the first field left must open twice more.
- Mint (tag 0): the policy is bytes, `unConstrData` fails.
- Withdrawal (2, one field), certificate (3, two), vote (4, one), proposal (5, two): everything is dropped, and `case` on nil has no branch.
- Spend without a datum: `None` has no fields, same failure.
- Hashed datums: the script info holds the resolved datum, so they're the same case.

## What's left
- By hand from prices: the best programs are about 15 bits (swap) and 11 bits (shop) smaller at nearly the same run cost. So one bit-saving trick is missing here, not a faster loop. I didn't find it.
- Overhead I couldn't remove: three lambdas for nils left by the datum's openers (12 bits, 3 steps), `case .. false` joining the two tests (18), naming the loop (68 in all), `[#tailList r]` (19).
- Dead by hand count, not built: one walker feeding every field to a waiting function (over 1,000 of run, the info record has 16 fields); a required value built from the datum for `valueContains`; an opener on lists with fields not split.
- Nil for both "good and one redeemer" and "outputs ran out" is a trap: it accepts when no payment is found. s1 avoids it by choosing the list that still holds the current output.

## Searches (moves.sh through slot.sh)
s4 60 s: 6,430.0 to 6,320.4. g-d 120 s, g-r 120 s, h-c2, h-w 75 s: nothing better than what's in the table. h-c 100 s: 6,045.0. h-v 75 s: 6,000.1. h-k 75 s: 6,126.4. I ran no control on the tool, so its silence isn't proof.
h-align 120 s: nothing below 6,000.1. A planned run on g-n was dropped.

## Not checked
moves.sh `--check` only: no any.sh, no judge run, no hand-made transactions beyond its 10,002. That `unValueData` takes every value a ledger output can hold is assumed.

## Blindness
Read only what BLIND.md allows. Three things leaked anyway: the session showed me the memory index and git status (names and scores, no layouts); BRIEF.md's "off limits" line mentions "builtins as branches", which may have led me to `#dropList` as a branch; moves.sh carries its own idioms, and `(\_ #headList)` and the loop that hands back the tail came from it.

## What would have to change
Losing 7 bits on swap gives a byte (862 to 855), 8 on shop (799 to 791). The three nil lambdas plus anything else would do it.
