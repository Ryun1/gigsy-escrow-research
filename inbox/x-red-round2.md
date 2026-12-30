# Red team, Round 2: the live crown, the one before it and four candidates

No breaking transaction found for any of the six that the contest's `rob` can express. Each one was read line by line; the tests below are a second opinion, not the argument.

| Program | Contest's `rob` | Real-ledger facts it needs beyond the common ones |
|---|---|---|
| r3-orch/posted-11472 (crown until 23:43) | HOLDS | outputs are Constr 0 (proves the redeemer's tag) |
| x0/base-11253 | HOLDS | the same |
| x0/base-11307 | HOLDS | outputs are Constr 0 (proves the winner is a key) |
| x0/base-11153 | HOLDS | outputs are Constr 0; redeemers map not empty, also in a refund |
| x0/base-11124 (crown from 23:43) | HOLDS | the two above; lower bound always closed, `Constr 1 []`; a Constr 0 datum field has no fields |
| x0/base-11038 | HOLDS | the same as 11153 |

## Why
- 11038's ending is `chooseList extra rest range`. It can only return `rest` (extra empty) or `range`. The last case accepts only an empty list there: `rest` must be empty, and `range` is Data, which `case` refuses. If a later version let `case` open Data, `range` is Constr 0 and branch 0 is the error, so it would still refuse. chooseList checks only that its first argument is a list, and it always is. The refund drops `rest`, opens the raw range to the start time, and returns the redeemer's fields, which must be empty.
- Poster: must equal an entry in the signatures, so a poster that isn't a signing key hash fails in both. Datum tags are ignored by both.
- Extra redeemer fields never reach the payment, except in 11124. They must be an empty list: 11472 and 11253 return them to a case where a non-empty list fails, 11307 and 11153 test them directly.
- 11124 builds `Constr tag extra` as the datum field. That code runs only for tag 0, and an output's datum field is Constr 0 [], Constr 1 [hash] or Constr 2 [datum]. So only `extra = []` can match, and it matches only "no datum". The script field is `closed` = [Constr 1 []] = None, so a stored script never matches.
- 11472 and 11253 use the redeemer's tag as the payment's constructor. Tags of 2 or more, or 1 with fields, match nothing. Without fields the refund path returns the tag, and only 1 passes.
- Own input: found by reference. After a non-empty tail (11472, 11253) the search goes on, but references are unique, so it runs off the end and fails.
- Not a spend: mint, withdraw and vote have one field, so no datum. A certificate opens to a credential with one field, so there is no deadline, and an integer index never equals an input's reference. Pool certificates and proposals start with bytes or an integer.
- Forced beyond the reference: 11153, 11124 and 11038 open the redeemers map in a refund; 11124 opens the lower bound in an award. The other three force nothing extra.

## Tests (candidates/x-red/)
- family.py, lab kit. 11472, 11253, 11307: 252,510 transactions in six families, 2,877 allowed, 0 differences. 11124, 11153 and 11472 again, with a seventh family (closing): 275,190, 0 differences. 11038: only ending, closing and lead finished (99,888, 66 allowed, with 11472 beside it), 0 differences; winners, datums, purposes, redeemers and crowds were stopped before finishing
- rob.mjs, the contest's own code. 11472, 11253, 11307: 47,316, 1,577 allowed. 11124 and 11153: 25,456, 601 allowed. 11038 and 11472: 20,827, 398 allowed. 0 differences, never dearer than the reference on an allowed one.
- trap.py refuses for all six; x10/witness.py and x1/trap_refscript.py agree with the reference for 11472, 11124 and 11038.
- mutants.py: seven copies of 11472 with one check removed; the families caught all seven. The script-winner copy was caught by one case only (families were thinned 5 to 7 times), so that part is thinly tested.
- assumptions.py: contexts no ledger makes, showing which program needs which fact.

## Budget: one difference, not in the contest's model
250 refunds with 9 other signers: the reference needs 16.99M mem (limit 16.5M), ours 7.1M to 7.5M. So ours goes through where the reference fails. `rob` allows 12 inputs and limits each run by itself, so it can't be said there. By my estimate it is about 15.5 KB, just under the 16 KB limit; not built. Any much cheaper contract has it. The opposite (ours over budget, the reference not) never appeared: 300 inputs, 250 outputs, 400 signers, 60 outputs with 20 tokens each.

## Not proved
- Ledger facts come from the contest's model, the Aiken standard library's types and memory, not the ledger's source. The coordinator is checking the lower bound.
- The node's own evaluator was not run. Two others agree (the kit's and Scalus). `rob` can't express tags over 999 or bent datums; only the kit tried those.

## 29 Dec, 13:50 UTC: payments that store only a datum's hash
The organiser found this hole in a contract of their own and added it to the judge (commit 3f049609). posted-11124 and snap5: HOLD.
- posted-11124 compares the payment's datum slot with `Constr 0 extra`, its tag already proved 0; snap5 compares it with the constant NoDatum. A stored hash is `Constr 1 [hash]`, so neither can match.
- `candidates/x-red/hashpay.py`, seeds 101 to 103: 120,000 aimed transactions, 0 differences; x6/UNSAFE-z2-notag caught 354 times, x10/UNSAFE-drop-winner-kind 629 times.
- The organiser's new generator (main at b5f55af4, copy in candidates/x-red/judge-new, run with arena-new.mjs): 50,000 transactions, 0 differences; z2 caught 220 times.
To do when the machine is free: add the aimed set to fast.sh. gen.py's own suite lacks wallet coins with a datum hash, tag 3, and mixes with a stored script.

## 29 Dec, 16:20 UTC: 11,038 after it was posted
HOLDS. The posted hex is r3-orch/snap5.hex, byte for byte; the organiser's main is still b5f55af4.
- family.py, all eight families run to the end on snap5 (this replaces the partial run listed under Tests): 290,190 transactions, 2,939 allowed, 0 differences. Log: candidates/x-red/family-snap5.log. "purposes" allows nothing in either contract, so it only shows that neither lets a non-spend through.
- New seeds, 0 differences: hashpay.py 30,000 (seed 9101), arena-new.mjs 8,000 (seed 9102); fast.sh on its fixed 143,416, 0 wrong.
- Still not proved: the ledger facts, against the ledger's own source. A separate agent is on that (inbox/x-red-fresh.md).

## 29 Dec, 16:45 UTC: ledger facts checked in source
A fresh agent read escrow.ak and 11,038 before our notes (inbox/x-red-fresh.md): HOLDS. It needs only two facts beyond the reference, both in source: every output is Constr 0, and a refund's redeemers map isn't empty. I read the cited lines for the TxOut tag, the redeemer check and `case` at protocol 11 (no Data before 12); they say what the agent reports. Read at the repos' main, not Preprod's release. Its tests: 60,000 more from the organiser's generator and 51,341 ledger shapes, 0 differences.
Still open: the node's own evaluator not run; the 250-refund budget gap stands.

## 29 Dec, evening: can an award run us out of budget when the reference fits? No, for 11,124 and 11,038
`candidates/x-red/award_budget.py`, lab kit costs, limits 16.5M mem and 10G cpu. An award allows only one redeemer, so no other Plutus script shares the budget.
| mem / cpu | Reference | 11,124 | 11,038 |
|---|---|---|---|
| Smallest award | 74,605 / 31.0M | 33,405 / 14.3M | 30,241 / 13.8M |
| Each signer before the poster | 2,166 / 1.69M | 1,101 / 1.29M | the same |
| Each input before the lock | 5,654 / 3.07M | 2,833 / 1.83M | the same |
| Each small output before the payment | 2,166 / 3.41M | 1,101 / 3.01M | the same |
- Everything else is constant or a comparison of the same two values in all three (tokens and datums add the same to each). Ours is lower on every row, so ours costs less on every award, whatever the mix.
- The limit isn't near either. Worst awards tried, counting only the bytes named, so larger than 16 KB allows: cpu, 1,000 bytes of tokens paid with the rest datums of small integers, reference 21.1%, ours 20.9%; mem, 442 inputs, reference 15.6%, ours 7.8%.
- By reading for the "constant" part, measured for the rows. The kit's evaluator, not the node's.

Commands and controls for all of these: inbox/r2-handover-92df5d.md.
