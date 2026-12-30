# Q37: likely Round 2 contracts, and the smallest exact program found for each

Every program below gives the same answer as its own compiled reference on every transaction tried that a chain can produce.
E and F come first: they are the two that answer how Round 1 was broken (a script address holding the poster's key hash; `inbox/Q35-round2-review.md`).
None of these is a Round 1 entry. Prices are for Round 1's twelve priced awards, in lovelace. For scale, Round 1's best exact program is 12,588.

## Results

| Variant | Rule added to Round 1 | Award | Bytes | Bits | Steps | Reference pays |
|---|---|---|---|---|---|---|
| **E** | winner's hash isn't the poster's, key or script | **12,331** | 208 | 1646 | 359.7 | 64,561 |
| **F** | winner must be a key, and not the poster's | **12,568** | 214 | 1688 | 354.7 | 63,681 |
| A | exactly one redeemer in the transaction | 12,203 | 208 | 1642 | 342.7 | 66,446 |
| B | exactly one input at any script address, instead of the own-contract count | 12,808 | 215 | 1702 | 393.7 | 62,111 |
| C | payout carries inline datum = the lock's own reference | 13,718 | 234 | 1854 | 374.7 | 64,878 |
| D | A, and the payout covers every asset in the lock | 11,670 | 198 | 1564 | 325.7 | 72,975 |

Combinations:

| | + one redeemer (A) | + one script input (B) | + tag (C) | + whole value | + A + whole value (D) | + value exactly equal |
|---|---|---|---|---|---|---|
| E | 11,952 | 12,557 | 13,467 | 11,842 | 11,419 | 11,626 |
| F | 12,146 | 12,751 | 13,660 | 12,035 | 11,613 | 11,819 |
| Round 1's own-key check | 12,203 | 12,808 | 13,718 | not built | 11,670 | 11,454 (with A) |

Two more: C without the lock count is 12,760 (`final-CN`). E plus "the winner isn't this contract" is 12,878 (`final-EG`).

Files: `candidates/r2fix-{a..f}/final-V-PRICE.src` and `.hex`, references `ref-V.ak` and `ref-V.hex` beside them.
V is the variant; EV and FV mean whole value, ED and FD add one redeemer, DQ, EQ and FQ want the value exactly equal.

## What each variant means
- **A closes payout sharing, not the real breaks.** It still lets a poster pay a script with their own hash. So do B, C and D.
- **F is the stronger fix.** E still allows an award to any other script, including the escrow itself, so a poster can award back with a past deadline and
  refund. EG stops only the escrow's own address, and costs 310 more than F.
- **When A makes the second-lock count redundant:** whenever the one-redeemer rule covers awards *and* refunds. Every input locked by this contract needs
  its own redeemer, so two locks mean two entries. If the rule covers awards only, two refunds together would pass and the count is still needed.
  Our A programs drop the count. The redundancy rests on the ledger listing every script run, read in the ledger source by an earlier session.
- **C, the form chosen:** `output.datum == InlineDatum(own_ref)` added to the payout test, lock count kept. Kept because "one transaction can't empty two
  locks" is a published promise, which the tag alone breaks.
- **D, the form chosen:** each asset in the lock is paid in at least that quantity. Exact equality is the other natural form, and cheaper.

## Reusable tricks, likeliest to carry over first
1. **`open k x`, the walker that passes itself along, `first`, and "skip one, open the next" handlers.** They survive every variant.
2. **Order of the outer definitions.** Two empty-string constants pad to a byte, so order alone is worth up to 7 bits. `order.py` tries every order.
   It turned E's 12,375 into 12,331. Run it on any final program.
3. **Hash-only self-award check**, `[#equalsData poster [first [first w]]]`. Exact for E; about 250 cheaper than Round 1's check in the same shape. For F add
   `(case kt #headList)`: a script has no branch, so it fails. That costs 237 on top of E.
4. **Whole value is cheaper than lovelace only.** `valueContains` on two unpacked values replaces two coin lookups: 489 less on E, 533 on A.
   Exact equality is `equalsData` on the two values, another 216 less. If Round 2 checks tokens, start here.
5. **One search for all three lists.** Without a lock count, signers, inputs and outputs share one loop: E to EA saves 379 even after paying for the redeemer count.
6. **The success value eats the leftover tail.** Pass `(\ _ extra)` or `(\ _ unit)` as the search's answer. `extra` must be empty to count as success,
   so the extra-field check is free. 10 bits less than a fixed answer plus dummy arguments.
7. **"Exactly one" as `(case [#tailList L] error GO)`**: 7 bits less than opening the list. **Second item of a list as `(case g (\ _ #headList))`**: 13 bits less than head of tail.
8. **Unwinding lock check** (compare each earlier input's credential on the way back). Needed for E, F and C. Dead under A; no use under B.
9. **`constrData tag (mkCons poster extra)` as the poster's key credential.** Only while Round 1's own check stays. Dead under E and F.

The references are lax in the same places as Round 1: the datum's tag, extra datum fields, and the deadline's type on an award are never checked. Checking them is inexact, as well as dear.

## How they were found
- A was designed from the contract alone first: 14,257 (`r2fix-a/cleanroom-best.src`). Its strict datum checks later proved inexact, so it is a design record, not
  a candidate. It gave the one-loop-for-three-lists shape. The rest came from crossing that with known programs.
- `candidates/public/ramosn-1958.hex` (12,588) is **exact** on every Round 1 test I ran (491,707 groups, grid included; not the official judge). It folds the coin reader into the handler for the
  validity range, lets that handler receive the signer list as its missing argument, and has the search take a list whose first item is skipped.
- `lead-b/HASHONLY-mix`, `HASHONLY-g6.pm` and `HASHONLY-h0` are all **exact against E**, malformed credentials included. E's 12,331 is ramosn's body with the hash-only check.
- Random search (a copy of Q7's optimiser, `valueContains` added, in `r2fix-a/rs`) helped only a little: E's ordering, and trick 7.

## Checked
0 differences everywhere below, apart from B's impossible case noted under "Not checked".

| Test | Size | Run on |
|---|---|---|
| Adapted Round 1 tests (redeemer shapes, grid, fake winners, same-key script, datum as winner, tokens, ledger-shaped, fuzz) plus odd credentials | about 480,000 transaction groups each | every final except DQ, EQ, FQ |
| The shared kit in `lab/r2`, full | 383,544 transactions | E, F, EA, FA, A |
| The shared kit, quick | 16,816 | E, F, EA, B, D, EG, EV, FV, ED, FD, DQ, EQ, FQ |
| The judge's own evaluator, against the reference's bytecode | 1,582, and prices equal to `lab/cost.py` | E, F, A, B, C, CN, D, EC, FC, DQ, EQ, FQ |

- Each check was removed in turn from E, F, EA and D: the kit noticed all 30.
- Round 1's transactions were first made ledger-true: one redeemer per script input, and tagged payouts for the C family.

## Not checked
- **The official judge.** It only knows Round 1's contract. No `ar measure` run was made, so this entry has no run rows.
- A real transaction, or the full emulator. Verdicts and prices were compared on the judge's own evaluator, on hand-built transactions.
- B (and EB, FB) accept a spend whose own input is missing from the transaction. The reference refuses it; no chain can produce it. If a Round 2 judge tests it, those three fail.
- Whether the organiser writes any fix this way. A different rule for *where* the check applies (awards only, say) changes the answer.
- F and EA are both 1 bit over a byte: finding 1 bit saves 44 on either. A few minutes of search on each found none, and every order
  and placement of the coin reader was tried (`place.py`), so it needs a real edit. The single-edit exhaustive pass was stopped halfway through F and never reached EA.
- B, C and the combinations with them or with the whole value had no search time; expect some slack, most of all in C.

## Reuse when Round 2 is published
Run from the repo root unless noted. `mkref.py` compiles every reference; `kit.py V FILE` runs the shared kit on a variant; `vmcheck.py v FILE` prices on the judge's evaluator;
`mk.sh V FILE` and `go.sh DIR TAG SECONDS` (from `candidates/`) set up and run the optimiser; `gen3.py` and `gen4.py` build the programs from named parts.
