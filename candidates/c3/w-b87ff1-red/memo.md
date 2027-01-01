# Attack on counter t7756.src (30 December 2026)

No hole found that the ledger allows. Nothing ran on a node. sha256 of the hex text: 51546cdba6cbfaba637d7422deb5c0e8b48f0e9055f7b0b14ceeb11a4de6fb85 (123 bytes and a 2-byte CBOR head).

## Run
`attack7756.py N SEED CASES`, then `scalus.mjs CASES`. The program is compared with `../counter/ours.hex`.
- Engine: seeds b1 (12,000) and b2 (24,000), 79,124 different contexts, of which 1,257 are labelled impossible (the ledger can make the shape of the other 77,867). Outputs in `out-b1.txt`, `out-b2.txt`.
- Scalus: 26,977 different contexts (`scalus-b1.txt`, `scalus-b2.txt`). It agreed with the engine on every one.
- One difference, on both machines: an info with tag 0 (a mint) and a spend's two fields. The ledger can't make it: a mint's info has one field, the policy id. The opener ignores tags. By the same reasoning an option with another tag than 0 or 1 would differ (not run here).
- 35 of 35 mutants caught. "The end of a list gives unit" refuses every right transaction it was shown, so it is weak evidence; "no output at our address accepted" covers that point properly.
- Budget: over all transactions the organiser's allows, ours needs at most 0.561 of its mem and 0.562 of its cpu in the groups, and less in all seven heavy ones (closest: a value of 1,250 tokens, 5.4% against 7.2% of the cpu).

## Every way to end
`unit` appears once: branch 1 of `case (new - old)`. To get there:
1. The first search hits an input whose reference equals the info's first field. No hit gives back a lambda, not unit. Policy, credential, voter and index never equal a reference.
2. The option opens on a field: None fails.
3. The output search hits; the value is equal, or `error`. It then goes on over the rest with k = [datum, script].
   - No first hit: the search returns the lambda k; `case` on a function fails.
   - A second hit, whatever its value: `(case V k)` applies a list: fails. The organiser's also refuses two outputs, whatever their values.
   - The end: gives [datum, script].
4. `case` gives datum and [script] to `#chooseList TAIL`, TAIL being the redeemers after the first. Empty: the datum. Otherwise the list [script], and #unConstrData fails on it. No redeemers: `case []` fails.
5. #headList of the datum's fields: NoDatum has none, a hash is bytes and #unIData fails, inline must be an integer. The tag isn't read, but only tag 2 can hold an integer.
6. The difference must be 1: 0 is `error`, anything else has no branch.

## Not covered
- A node, or a submitted transaction.
- Full validity: the grids set outputs and redeemers directly, so ADA may not balance and some extra redeemers have no matching purpose. Neither program reads what would show it.
- 2 of the 11 certificate kinds and 5 of the 7 governance actions; the argument in 1 covers them.
- Purposes of later protocol versions.
