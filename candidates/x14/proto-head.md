# Helper protocols (Q101, x14)

## Controls: both passed, twice; the second time with none of today's caller code or sizes as input

**The first run was not clean.** Today's caller code was never a seed or a kept part of its own (the regions were the plant's), but three things from today got in: the size limits (today's size of each caller + 12 bits), the case set (`live.sharp`, gathered in runs on snap5), and a hand-written list of conventions that has today's in it. The `open` plant had the same three. So both were rerun.

**The rerun reads only the plant file** (`control.py`, `controlo.py`, `ctlrun.py`, `ctlruno.py`; no import of `lay.py`/`sjobs.py`, which hold snap5's code). By rule:
1. *Helper*: the let-bound term that calls itself (for `open`: the one that doesn't).
2. *Conventions*: for `search`, the hit is replaced by every term of 23 bits or less from: a name in scope, 16 builtins, unit, true, false, error, `\_ atom`, `\z z` (51). For `open`, the branch after unConstrData is every name, `[a b]`, `(case a b)` over the names there, in both parameter orders (72). `#headList` and "k first" are in there because the grammar makes them, not because they were named.
3. *Regions*: every use of the helper, climbed to the nearest builtin (`open`: the use and the lambda round it). *Kept*: the largest parts beside the use of 19 bits or more.
4. *Limits*: one common limit for all callers, 8 bits, then 6 more each round, until a convention has every caller and no other can still beat it.
5. *Cases*: starts from the five fixed ones in the searcher (3 allowed, 2 refused), plus the counterexamples each run finds; every solution is checked on the whole set.
6. The winner is put together by rule (`ctlasm.py`).

| Plant | Before | Rounds | Winner | Callers' least bits | Built |
|---|---|---|---|---|---|
| `w0/plant-blind2` (hit = identity) | 11,823 | 8, 14, 20, 26, 32, 38; none cut short | hit = `#headList`, the only complete one; 0 others could still win | 34, 30, 36 | `cA.src` **11,038**, 1511 bits, 281.8 steps, 0 of 143,416 wrong |
| `plantk` (k last, mine) | 12,196 | 8, 14, 20; none cut short | `\k x`, k first, the only complete one | nine at 16, one at 20 | `cK.src` **11,038**, 1511 bits, 281.8 steps, 0 of 143,416 wrong |

What the reruns still take for granted: both plants were made from snap5 by one change of convention, so everything outside the callers' regions, kept parts included, is snap5's code; I wrote the rules, the 19 and 23 bit limits and the list of builtins allowed in callers (7) knowing the answer. They show that the method finds a better convention one step away and refits every caller. They don't show that it finds one that needs another layout.

## How to read the numbers

**Every "at least" holds only for the region searched. It bounds refitting that caller, not the convention**, since a caller may win by being nested differently (W23's inputs caller, +5 where the narrow region says +19). What each region held:

| Caller | Inside the region | Kept whole, outside it |
|---|---|---|
| Signers | the call and the `case` on the transaction's fields after the range | the test `[#equalsData poster]`; what follows (unMapData, the map's one-entry check) |
| Outputs | the call, and getting the winner's credential tag and key hash from its pair | the test, the outputs list, the credential pair; the comparison with poster and `#chooseList` (both leftover checks) |
| Inputs | the call and what is applied to its result, for each of 8 fixed answers of the test | the test itself, and `[open (\ _ #headList)]`; the map entry the value goes into |
| `open`'s callers o1 to o8 | the call and its nesting | the continuation, and the thing opened |

