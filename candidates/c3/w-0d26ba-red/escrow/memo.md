# Attack on escrow best-10289.src (30 December 2026)

No hole found: no ledger-possible context where it answers differently from ours.hex, by trace or by test.

## Trace
O opens a record and hands its first field and the remaining fields to a function. W finds an element and returns #headList; it fails on an empty list.
The shared descent is `O K1 (case tag red low)`, K1 = `\w. O K2 w`, K2 = `\c _. (case (case tag A B) #chooseList)`. Arguments left over at the end, in order: wr (the opened record's other fields), rtail (the redeemers map without its first entry), fields (the redeemer's fields).

| | award (tag 0) | refund (tag 1) |
|---|---|---|
| record opened | the redeemer | the lower bound |
| w | the winner | the bound's kind |
| c | the winner's credential | the time (I) |
| wr | redeemer fields after the first | [closure flag] |
| check | the payment is found, then the credential's first field isn't the poster's key | not (start <= deadline) |
| end: `chooseList wr rtail fields`, must be nil | wr empty, so rtail must be empty; wr not empty gives fields, which isn't empty: fails | wr is never empty, so fields must be empty; rtail isn't looked at |

- Tag: `case tag red low` has two branches, so 2 and up fail. The second `case tag A B` can only repeat that. One tag drives both, so a path can't be entered as one and finished as the other.
- Number of fields: exactly 1 on an award, exactly 0 on a refund, from the last row.
- Credential tag: it's the payment's constructor. A real output is always Constr 0, so a winner with tag 1 or more matches nothing. With outputs of another constructor (impossible) the target does answer differently: 10 contexts, no others.
- Poster as winner: only the credential's key is compared, so any staking part is refused.
- Leftover fields as datum or script: the payment's last two fields are a constant, so no.
- Minus infinity (Constr 0 []) and plus infinity (Constr 2 []) have no field, and `case fs k` with one branch fails on an empty list.
- Closure flag: its value is never read, only that it's there. The ledger's transValidityInterval (Conway) makes only `lowerBound t` and `LowerBound NegInf True`: always True, never plus infinity.
- Mint, withdrawal, vote: the info has one field, so `case opt` fails. Proposal: the deposit is a number, so unConstrData fails. Certificate: the "poster" becomes the certificate's credential hash (this script's), which would have to be among the signers; even then the own reference is a number (award) and there's no deadline (refund). No datum: `case opt` on None's fields gives nothing to open and fails.
- `case` on constants was checked against plutus's caseBuiltinDefault (one-branch bool, list and pair, integers in range).

## Tests (attack.py, sc.mjs, mutants.py, budget.py)
Two passes, every context on scalus and engine.py, which agreed on every answer and budget. A rule oracle written from ours.ak agreed with ours.hex on all contexts marked possible.
1. All families but the two below: 110,218 contexts, 103,102 marked possible. Target: 0 possible differences, 10 impossible (above).
2. "refund's end" (39,868) and "leftover payment" (21,618): 61,486, of which 41,511 marked possible. Target: 0 differences, impossible ones included.

Families B2 and B3 were added after pass 1. They draw from the same random stream, so attack.py now makes other random cases than pass 1 did, and the whole present corpus has not gone through scalus in one run.

Known-bad, possible differences in pass 1 and pass 2: UNSAFE-d1 2,000 and 3; UNSAFE-c2 13 and 6; UNSAFE-o1-trap 0 (**missed**) and 170. The miss: no output had a datum built from the redeemer's leftover fields (Constr 1 [w, hash] paid with that datum hash). "leftover payment" was added because of it, so that catch wasn't blind.

Mutants (engine.py only, at most 3,000 possible contexts a family, 21,370 in all):
- 9 made by hand, one check dropped in each, all caught. One of them ("first input's value") already refuses the plain award.
- 779 one-node changes: 751 already refuse a plain award or refund, 18 caught, 10 survive. All 10 survivors give a one-branch `case` on a list a second branch for the empty list. I followed each by hand: it's never reached, or still fails. So only 18 of these really tested the harness.

Budget: 1,295 accepted runs (up to 350 inputs, 350 outputs, 130 signers, 110 policies or names, deadlines to 100,000 bits), 58 repeated on scalus. The target was never above theirs in mem or cpu; highest ratio 0.505 mem and 0.992 cpu on awards, 0.495 and 0.729 on refunds. If no run costs more, no batch or mix with other scripts fits theirs and not ours. signers.py on the target: 0 of 18,657 batch shapes.

## Not covered
- No transaction was built or sent through a real node or ledger library; "possible" is my own marking.
- Datums of another shape (ruled out by the brief), and protocol versions below 11, where the program can't run.
- The hex was made by tohex.py from the .src. Another encoding wasn't tested.
- That ours is never dearer is measured on a grid, not proved.
