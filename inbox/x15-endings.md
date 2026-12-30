# x15: an award ending that eats spare arguments for free? Not in the order snap5 delivers them

Question (W25, inbox/Q111): can the award take a shared `_` binder's value at no cost, saving a step (6.9) each?

**Answer: no, for snap5's order of arrival, up to 31 bits (`#chooseList` is 19 with its two forces). One spare already fails, so all four do.**
**One free eater exists in another order:** `#chooseList extra rest ENTRY`, where ENTRY is the first redeemers entry (a pair), in place of `range`. The last `case .. error unit` refuses a pair just as it refuses `range`.

## What that would be worth
It drops the shared `_`, and moves `[.. range]` (an application and a variable) into the refund: 3 steps, no bits, so about 11,017. It doesn't reach 11,012. It needs ENTRY to arrive after `rest`, and `case` on the map delivers ENTRY first. I found no free way to swap them: naming ENTRY and passing it costs what `range` costs now.

## Search (`candidates/x15/ending.py`, `run.py`, `natural.py`; evaluator: lab/r2/engine.py)
Terms: every variable among tag, fields, range, deadline list and poster; 59 builtins, partly forced too; lambda, application, one- and two-branch case, force and delay, constr 0 or 1 with at most one field; unit, booleans and 0, 1, 2, 6.
Endings: `case X error unit`, `case X unit`, `case X unit error`, and X alone. Cases: 10 lists of extra fields, 4 of remaining entries, 3 ranges.
| Order of the arguments | Searched to | Found |
|---|---|---|
| no spare, range, any order (control 1) | 23 bits | only `#chooseList`: extra rest range, or rest extra range |
| one NIL, range, any order (control 2, planted) | 28 bits | only `\ _` in front of `#chooseList` (23 bits, saves nothing) |
| ENTRY, with or without range, any order | 28 bits | `#chooseList` with ENTRY last; otherwise a `\ _` first |
| NIL and ENTRY without range, any order | 28 bits | only with a `\ _` first |
| two NILs without range, any order | 28 bits | none |
| two NILs with range; NIL and ENTRY with range; two NILs and ENTRY; three NILs, with or without ENTRY; any order | 25 bits | none |
| snap5's order: extra, [ENTRY], rest, [range], then 0 to 3 NILs | 31 bits | only today's |
Splitting the checks (one of the two done elsewhere) gives only forms with one lambda per value dropped, to 27 bits. So no free eater there either.

All of this was rerun after a fault in the step counter was fixed (see inbox/x15-triple.md); the answers are the same.

## Why (by argument)
When the payment check passes, the award's body becomes one value, and the waiting arguments go to it. To take k of them without a lambda it must be a builtin with k or more arguments, or return a function it was given, and none of the waiting values is a function. Only chooseData takes more than three. It needs Data first, but the extra fields (a list) come first. Fed `range` beforehand (31 bits) it returns the extra fields and drops the rest unchecked.
A NIL can't stand in for `range`: with extra fields present, `#chooseList` would return the NIL and the last case would accept it. The deadline list can't either: a datum without a deadline makes it empty.

## Not covered
The payment check and ending changed together, other builtins of protocol 11 that the kit lacks, other constants, and layouts that deliver the values in another order. Any value the last case refuses will do as the third argument: a non-list, or a list that is never empty. A layout where such a value arrives by itself after `rest` saves the 2 steps `range` costs.
