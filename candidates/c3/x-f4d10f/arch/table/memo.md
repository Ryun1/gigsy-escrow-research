# The path as data (arch/table, 30 December 2026)

**Result: dead on counter and escrow, as measured. The other six have fewer descents, so the same arithmetic rules them out; nothing was built for them. No find, no near miss.** The closest table program is 1,735 dearer than the best counter (7,775, which appeared while this ran) and 1,518 dearer than the best escrow. Nothing was handed in.

Prices are before rounding, from `chk.py`: the exact-cost engine in `lab/r2`, extended with constants of type list of integer, bool, unit. "Even" is 5.5 a bit plus the run, without rounding to bytes. "Full" means 0 wrong of 10,002 (6,002 judge's rows and 4,000 uses other than spending). "Scored" means only the two scored transactions were run. None went through keep.sh or a budget check.

`ctl` is escrow's best, or counter's 7,859, with its landings (outputs, redeemers, purpose) given names, so the table versions share its body. Compare a variant with ctl for the idea itself, and with best for the contract.

## Counter
| File | What | Bits | Steps | Price | Tested |
|---|---|---|---|---|---|
| counter-7775 | best now, by another agent | 969 | 259 | 7,774.86 | full (moves.sh) |
| counter-best | 7,859, the start for everything below | 982 | 265 | 7,858.21 | full |
| counter-ctl | the same, landings named | 1,042 | 274 | 8,272.52 | scored |
| counter-E | (ints 1 6): drop n, hand the head to the handler, one walk along the open transaction | 1,222 | 314 | 9,510.29 | full |
| counter-E2 | E as a coroutine: handler gets value and reader | 1,218 | 319 | 9,544.90 | scored |
| counter-S | no path: a spreader hands all 16 fields over | 1,156 | 468 | 10,206.24 | full |
| counter-C | pattern as Data: Constr n = drop n, open or hand on | 1,497 | 432 | 11,907.32 | full |
| counter-C2 | C, opening through the shared opener | 1,563 | 462 | 12,481.15 | scored |
| counter-B | whole path as 15 opcodes (open, hand, tail, take, skip) | 1,456 | 557 | 12,548.47 | full |
| counter-A | one reader called with a path for every value | 1,490 | 733 | 14,264.68 | full |

## Escrow
| File | What | Bits | Steps | Price | Tested |
|---|---|---|---|---|---|
| escrow-best | 10,289 | 1,471 | 248.5 | 10,288.57 | full (moves.sh) |
| escrow-ctl | landings named | 1,491 | 253.5 | 10,459.11 | scored |
| escrow-P | helpers handed over by case on a constr | 1,525 | 255.5 | 10,648.95 | scored |
| escrow-JJ | two descents a call | 1,515 | 262.5 | 10,653.42 | scored |
| escrow-E | (ints 1 4), leftover handed on | 1,685 | 295.5 | 11,806.56 | full |
| escrow-E2 | coroutine | 1,701 | 303.5 | 11,949.95 | scored |
| escrow-G | one loop for both searching and the table | 1,810 | 382.5 | 13,112.91 | full |
| escrow-C | pattern as Data down to creator and deadline | 2,135 | 768.5 | 17,804.26 | full |

The pattern on escrow costs 664 bits and 520 steps more than the best.

## The arithmetic
One more field, measured by adding it (Em, Cm, ctlm):

| | Bits | Steps | Lovelace |
|---|---|---|---|
| code: `(case [#dropList n T] (\ x _ ..` | 67 | 9 | 440 |
| table entry in E | 13 | 22 | 232 |
| pattern leaf in C | 28 | 33 | 395 |
| open one more record in code, `[J ..]` (by hand) | 16 | 8 or so | 145 |

- **An ordinary descent can't be beaten.** The opener call is 16 bits; an entry's own run is 161, more than the whole call. This doesn't depend on the program's length.
- **Only far fields gain**, those that need a dropList: 208 each. A field next to one already named costs a 4-bit lambda in code.
- **When E pays.** It is 1,260 dearer than ctl on counter and 1,358 on escrow, two far fields already in the table. So 7 more are needed, 9 in all, in one open record. The transaction has 16 fields, so at most 8 can lie apart. Counter has 2 and escrow 2. As a length, by estimate: a program of about 2,000 to 2,500 bits that reads 9 far fields, which this ledger's transaction can't offer.
- **When the pattern pays.** 45 a leaf against 3,629 fixed: 80 more far fields. Never.
- **The header alone is close to the prize.** By hand count, all of counter's navigation that isn't a name is about 230 bits. The reader and its constant take about 215.

## Which part is to blame, and what changing it did
- A: every value starts again from the root, 733 steps. B walks once: 176 steps less, still a round for every skipped field.
- C puts the skip in the constructor's tag: 125 steps less than B. But a node is 3 bytes of CBOR, 24 bits, more than the opener call it replaces.
- E drops nesting, and leaves opening to code: 118 steps and 275 bits less than C. What remains is the loop (about 170 bits) and 22 steps an entry.
- E2 removes the end-of-list branch: 4 bits less on counter, 16 more on escrow, more steps on both.
- G shares the loop with the search, hoping to get the reader free. The general loop costs 125 bits more than two loops.

## By hand only, not built
- Integer eaten with quotient and remainder: about 98 bits of code to save 5 bits an entry against a list of integers: from about 15 entries, and two dearer builtins a round. #indexByteString also needs a counter.
- List of bool choosing between two combinators, `[A [B ..]]` built by the loop: about 10 steps and 2 bits an instruction against 16 bits and 2 steps, so about 22 gained each. The loop is about 150 bits, so it needs about 40 instructions with no name between them. The longest such chain here is 2.
- Holes compared inside the pattern: at least a leaf (395) against about 370 for the equalsData in code. And "no second output at this address" isn't a pattern but a search, so the matcher would need a second kind of node.

## What would have to change
A builtin that maps or folds over a list, or an entry that lands in under about 10 steps.

## Carries over
- Constants of type (list integer) cost 9 bits an entry and 26 for the rest, and `case` takes them apart. The fast search doesn't know them; `chk.py` prices them.
- `case` on a constr to pass several arguments: 19 + n bits against 4n, and n - 2 steps less. Level at 5 arguments, a gain from 6 (by hand). No contract here has six.
- escrow-10223-Ennyw lets out 6 of 14,046 test transactions (moves.sh --check). Don't copy from it without finding out which.

`arch/all/escrow-10289-*.src` price at 10,333, not 10,289: their Data constant is spelled a byte longer (9f..ff) than in `candidates/c3/escrow/best-10289.src` (82..). Start from the latter.

`S.inc` and `dbg.py` are leftovers.
