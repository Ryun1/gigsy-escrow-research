# Q39: clean-room design a2 (Round 2)

Best: `candidates/r2-blind-a2/d9.src`, award **12,446**, 220 bytes (1,743 bits), 292 steps. EXACT on `--full` (383,544 transactions, 0 differences).
The 11,000 aim was **not** reached. Nothing I found gets close to it.

## Shapes built (all EXACT; "full" = the 383,544-transaction run, "quick" = 17,316)

| File | Shape | Award | Test |
|---|---|---|---|
| a2, a3 | Field helpers on Data (`fields`, `first`) + one search function taking a test; inputs, outputs and signers searched one after another | 12,868 / 12,736 | quick |
| b1 | Same searches, one helper that opens the first thing in a *list* | 12,782 | full |
| c3 | Sequential searches; the signature search's *answer* is the creator, compared once with the winner's key (or, in a refund, with the redeemer) | 12,554 | full |
| d3 | Nested: the payment is searched for *inside* the test that finds the lock's input | 12,503 | full |
| d6 | d3 with searches answering unit, and the signature list handed over only once the rest has passed | 12,490 | full |
| d9 | d6 with the checks reordered, so the constant needs 1 bit of filler and not 7 | **12,446** | full |

Variants that priced within about 1% (quick or price only): shared fixpoint (v1, d4), inlined helpers (v2, v3), raw-list search (v5), no `headList` variable (d5).

## Sketched, not built (bits counted by hand)

- Three inline loops, no shared search function: about 100 bits more than a shared one, saves about 25 steps.
- Spreading a list over many lambdas: 4 bits a field but about 14 steps a field, so 16 transaction fields cost about 1,500.
- Two-field "open" helper: definition costs more than the four or five uses save.
- `nth field` helper: 38 bits a use against 16 for `first`; loses.
- Checking each output field by field: dearer than building the expected output once.

## Checks proved by something else, and why that is sound

- **Redeemer tag is 0** (award): the tag is used as the constructor number of the expected output. Every ledger output is `Constr 0`, so any other tag matches nothing.
- **Winner is a well-formed address**: it equals the address of a real output. Its credential tag is still checked, because scripts can be paid too.
- **Purpose is a spend**: not checked by itself. Minting, rewarding and voting have no second field. A certificate or proposal's second field gives no usable datum: an award then needs an input whose reference is an integer, and a refund needs a deadline that isn't there.
- **Extra redeemer fields, one redeemers entry, key credential, not the poster, whole-output equality, own input by full reference** are all checked directly.

## What I learned

1. Almost every change of abstraction (helper or inline, shared or local recursion, bound or repeated builtin) came out within 100 lovelace. Gains came only from making a value do two jobs.
2. A strict argument is a free `and`: `(case CHECK list)` in a search's list argument costs 6 bits, against 8 for a discarded lambda and 11 for `(case X error Y)`.
3. Nesting the payment search saves reopening the lock's input, and makes the single list helper pay off.
4. The definite-length constant `82 d87980 d87a80` is priced a byte shorter by the kit; the judge gave the same price for d3.
5. A finite or infinite lower bound always carries closure True (`Constr 1 []`), so its tail is a ready-made `[None]`. Using it was 8 bits and some steps too dear here.
6. The Data constant is padded to a byte. Moving checks from before it to after it (none dropped) took the filler from 7 bits to 1 and saved a byte. The checks are strict and can only fail, so order doesn't change the answer.

## Where the money goes (d9, by hand)

Roughly 300 bits reaching fields, 300 bits of helpers, 220 bits for the refund branch, 500 for finding the value and matching the payment. Run time is 2,766, of which about 540 is `equalsData`.
A large saving needs a way to get the locked value without searching the inputs by reference, or signatures without a second search. I found neither.
