# Blind attack on the escrow at 10,174: CLEAR

- File: `find-10174/red/f.src`, hex sha256 without a newline `a9ddfa48f8d1df3d7829a6fb25e61ebc37fae47359c5983fd6d75d43dec41731` (with the newline `1640b5f0..`). The hex is what the .src gives.
- Reference: `candidates/c3/escrow/ours.hex`.

## By hand: the ways it can succeed
The end is `(case X error unit)`, `X = [(case fs AWARD [lessThan deadline]) R]`. Only `true` or an empty list gives unit.
R runs the signer search first (it fails if the poster isn't there), then by redeemer tag: 0 gives the list of redeemers, 1 gives the start time as an integer, anything else fails.
1. Refund: no fields, so `lessThan deadline` is applied to R. Tag 0 hands it a list and fails. Tag 1: true only if deadline < start. No start time leaves no field to read, so it fails.
2. Award: at least one field, and AWARD returns `#tailList` applied to R. Tag 1 hands it an integer and fails. Tag 0: empty only if there is exactly one redeemer.

| check in ours.ak | what enforces it |
|---|---|
| poster signs | the search over the signers inside R, on both paths |
| exactly one field on an award | leftover fields go into the payment's datum, `Constr 0 [leftover]`, which no ledger output has |
| winner is a wallet | the credential's tag is also the payment's constructor, so a script needs an output `Constr 1 [..]` |
| winner isn't the poster | equalsData true has no second branch, so it fails |
| one redeemer | tailList must be empty |
| the lock's own value | the input search compares the whole reference, then takes that output's value |
| exact payment, no datum, no script | whole output compared; "no script" is the lower time bound's closed flag, `Constr 1 []` |
| refund is `Constr 1 []`, start after the deadline | way 1 |

The one leaning on the ledger: the lower bound's closed flag is always true. It is, for a finite start and for none.

Other purposes: mint, withdrawal and vote have one field, so there is no second one to open. A proposal's first field is an integer, which can't be opened. A certificate's first field is our own script credential, so our script hash would have to be among the signers. The reference refuses for the same reasons.

## Run
- attack.py, on the judge's own machine and on engine.py: seed 20261231, 171,727 contexts (144,468 possible); seed 424242, 171,692 (144,491 possible). 0 possible differences. 6 impossible ones in each. An oracle written from the text agrees with the reference; the two machines agree on answers and budgets.
- purposes.py: 122,232 contexts, 33,856 where the ledger could run our script. Every certificate kind (0 to 10), all 7 governance actions, 3 voters, mint, withdrawal, redeemers of tag 0, 1, 2, over the judge's two scored transactions and a hostile version (start 2^62, every key hash in the certificate or proposal signs). Neither program opens any, and the two never differ. Five control programs that read a wrong field are each opened by it.
- fuzz.py, 1 to 3 edits anywhere in valid transactions: seeds 20261231 and 777, 200,000 each. 1,851 and 1,825 differences, all where the edit changed the lower bound's closed flag; 0 with it as the ledger makes it.
- more.py, seed 20261231: 6,000 whole transactions with 1 to 5 locks, 1,585 accepted, 0 differences in any run.
- lab/c3/any.sh with 3 extra seeds, on a copy: exit 0, cost 10,174; Round 2 quick checks pass.

## Mutants
- By hand: 18 of 18 caught. One, "refund with no start time", was first written wrongly and did nothing; rewritten in more.py it opens 12 of 12. "Only the first signer" is caught by wrong refusals (the log says MISSED because it counts wrong acceptances only).
- One-node changes: 772; 747 already refuse a plain award or refund, 16 caught, 9 survived.
- Of the 9: 7 add a branch for a list that is never empty there, or whose result then fails; 1 is the same program (inner tag, award already forces tag 0); 1 is a real hole the sampled run missed: the payment's constructor from the redeemer's tag, with `Constr 0 [script, hash]` and a payment with that datum hash. The full attack.py contexts catch it (2 of 103,132, survivor.py). f.src refuses it.

## Budget
1,295 accepted runs with up to 350 inputs, 350 outputs, 130 signers and 110 tokens: never dearer than the reference in mem or cpu. Highest ratio: award 0.504 mem, 0.992 cpu; refund 0.490, 0.727. 58 repeated on the judge's machine, 0 disagreements. Every run being cheaper, any batch the reference fits fits here.

## Not covered
- No real node; the judge's machine and engine.py only, at protocol 11.
- `candidates/y0/run.sh` (the full Round 2 check) wasn't run.
- Datums outside the described shape were only met by the random edits.
- Certificate and proposal layouts are written from my knowledge of the ledger, not dumped from it.
