# Attack on counter r7734.src (30 December 2026)

No hole found that the ledger allows. Nothing ran on a node. sha256 of the hex text: 381e9b505893248e3e5986c40da3c972dfe8c97a5980193bf1617bb23985d41e (122 bytes and a 2-byte CBOR head).

## Run
`attack7734.py N SEED CASES`, then `scalus.mjs CASES`, against `../../counter/ours.hex`.
- Engine: seeds c1 (9,000) and c2 (12,000), 59,848 different contexts, 1,257 of them impossible.
- Scalus: 26,973 different contexts (the whole b1 set of t7756, and what c1 adds). It agreed with the engine on every one.
- One difference, on both machines, the same as t7756: an info with tag 0 (a mint) and a spend's two fields. The ledger can't make it.
- 39 of 39 mutants caught. Three open for nothing right, so they're weak: "the end of a list gives unit", "compared with the datum's place", "new datum read from the old one".
- Budget: at most 0.565 of the organiser's mem and 0.566 of its cpu in the groups; lower in all seven heavy ones (closest: 1,250 tokens, 5.4% against 7.2% of the cpu).

## Every way to end
The scanner `W x k list`: key = x's first field, V = x's rest. A row is opened into a and R.
- Miss: on with the tail, nothing left waiting. End: k itself.
- Hit: `(case R (case V k))` then the tail: k gets V's head, V's tail, R's head, R's tail, the list's tail. An empty V or R fails.

`unit` appears once: branch 1 of `case (new - old)`.
1. Inputs, key = the info's first field. A policy is bytes, a certificate's or proposal's index an integer, a withdrawal's credential and a voter records with one field. A reference is Constr 0 with two. None can be equal, so the end gives k, a function: not unit, refused.
2. Hit: k opens the option (None fails) and takes exactly six: datum, [], [], our output, [], the other inputs.
3. Outputs, key = our whole address. None: k, a function, and `case` on it fails.
4. Hit: `\ own _ new`; unequal is `error` whatever the position. The organiser's refuses too: if it's the only match the value is wrong, otherwise there are two.
5. Equal: on over the tail with k = [datum, script]. Another hit applies that list to a value: fails. The end gives the list.
6. `case` gives datum and [script] to `#chooseList TAIL` of the redeemers: a second redeemer picks [script], a list, and #unConstrData fails. No redeemers: `case []` fails.
7. NoDatum has no field; a hash is bytes, #unIData fails; inline must be an integer; the difference must be 1.

Odd shapes: every input row has two fields, every output four, an address two. Whole Data is compared, so nothing short passes. The scanner and opener ignore tags, which only matters for the impossible info above.

## Not covered
As in `../memo.md`: a node, full validity (ADA may not balance, some extra redeemers match no purpose), 2 of 11 certificate kinds, 5 of 7 governance actions, later protocol versions.
