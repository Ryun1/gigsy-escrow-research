# Q38: clean-room design a1

Starting angle: the smallest program, plus only what exactness forces. No existing solution was opened. All files are in `candidates/r2-blind-a1/`.

## Result

| File | Award | Bytes | Shape |
|---|---|---|---|
| `j` | **12,077** | 214 | best: fields by `case`, loop returns the fields after the list it searched |
| `f` | 12,082 | 213 | as `j`, but the transaction goes through the opener `O` |
| `i` | 12,121 | 215 | `j` before the loop's arguments were swapped to remove padding |
| `k` | 12,222 | 217 | `j` with the winner's tag checked outright, so it doesn't lean on the reference-input rule |
| `g` | 12,248 | 216 | loop returns unit; redeemers fetched by number |
| `d2`, `c2` | 12,322, 12,359 | 216, 217 | opener is a function on lists, not a branch |
| `b` | 12,644 | 220 | first version with fields by number |
| `a` | 12,867 | 225 | first sketch: loop takes a list, every check separate |

`j`, `k`, `i`, `g`, `f`: 0 differences on `--full` (383,544 transactions). `j`, `f` and `g` are also SAFE on 50,789 in the judge (`f` as compiled by Aiken, one byte longer). The others: 0 on the quick test only. The 11,000 aim was not reached.

## Architectures compared (bits estimated before coding)

1. One search loop with a predicate, plus one "open the first element" helper: about 1,750. Built; everything above descends from it.
2. One equality loop for signers and outputs, a separate loop for the lock: about 1,850. The second loop costs more than the predicate saves.
3. One loop taking (key, how to read an element) and returning what it found: within 10 to 40 bits of 1, dearer once results have to be sequenced. Not built.
4. Outputs outside, inputs inside, with a loop that returns false at the end: more bits, and the payment is rebuilt for every output. Not built.
5. Opener on elements instead of lists: shorter for the context and inputs, but 16 bits more for every chained step. Not built.

## What saved most

- **The recursive function is itself the list branch**: `case t [s s]` with `s = \s x t. ..`, instead of `[s s t]` with `case l (\x t. ..)` inside. 18 bits and about 10 steps.
- **The opener is a branch too**: `O = \x _. fields of x`, used as `case list O`. It never needs headList.
- **Tags as numbers that must be 0.** The redeemer's tag is the tag of the payment being built, so any other tag matches no output (every output is Constr 0). The winner credential's tag is the index of the field searched for the lock: a script winner (1) searches the reference inputs, which can't hold the lock's own reference, because the ledger refuses a V3 transaction whose inputs and reference inputs overlap (from memory, not looked up).
- **An empty list as true.** `case` sends [] to branch 1, like True. The lock's predicate returns the tail of the redeemers map, so a second entry can't count as success.
- **The signers' search returns the fields after it**, whose head is the redeemers map.
- Award or refund is chosen by whether the redeemer has fields; the refund then needs tag 1.

## Tool finding

`lab/r2/tohex.py` goes through Aiken, which rewrites a data list constant from `82..` to `9f..ff`: one byte, 44 lovelace. `candidates/r2-blind-a1/enc.py` keeps the source's bytes. Judge a `.hex` from `enc.py`, not the `.src`.

## Where the money still is

Bits are 78% of the price. Largest parts: loop 243 bits and 89 steps, refund-only code 243 bits, payment 256, winner check about 145 bits. Three searches seem to be needed.

## Tried or worked out, no gain

Naming headList, unConstrData or equalsData; byte equality for keys (three unBData cost more than two equalsData); taking NoDatum and None from the transaction (not always there); reusing the redeemer's empty tail to build them (+26 bits); choosing a refund field by its tag (a datum with extra fields breaks it).
