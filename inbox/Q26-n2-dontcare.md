# Q26 (n2-dontcare): don't-care minimisation from ledger facts: refuted within the range measured

Based on ramosn's entry (`candidates/public/ramosn-221.src`, 13,002, 1750 bits) and before that on `lead-b/zero-best.src`. Nothing exact came in under
13,002. The facts are real, but the skeleton already uses every one that pays, and every distinction left is needed on contexts the ledger can make.

## Facts (cardano-ledger and plutus `master`, read 2026-12-28, not a release tag; nothing run on a node)
| # | Fact | Grade, source | Used? |
|---|---|---|---|
| 1 | Inputs sorted by reference (id, then index), no duplicates, never empty | PROVEN: Conway/TxInfo.hs `Set.toList txInputs`; derived Ord TxIn; validateInputSetEmptyUTxO | yes: the later lock refuses |
| 2 | Reference inputs sorted, disjoint from inputs at PV11 | PROVEN: checkReferenceInputsNotDisjointFromInputs | no use |
| 3 | Signatories sorted, distinct | PROVEN: Alonzo TxInfo, `Set.toList reqSignerHashes` | no: the poster can be at any place |
| 4 | ADA entry first, always present, one token name; minimum ADA so positive in new outputs; then policies and names ascending | PROVEN: transValue is coin `<>` tokens, AssocMap.union keeps the left side first; validateOutputTooSmallUTxO. Very old foreign inputs: ASSUMED | no: opening two maps by hand costs +37 bits over lookupCoin (earlier entry) |
| 5 | Spending purpose = Constr 1 [ref, Maybe datum]; its input is among the inputs | PROVEN: scriptPurposeToScriptInfo, redeemerPointerInverse | yes: other purposes fail in the search |
| 6 | Other purposes: 0 [policy], 2 [credential], 3 [index, cert], 4 [voter], 5 [index, proposal] | PROVEN: same, constructor order in V3 Contexts.hs | yes, no tag test |
| 7 | Purpose datum = the inline datum, or the witness datum of the hash, or Nothing | PROVEN: getBabbageSpendingDatum | no: purpose is the shorter path |
| 8 | Exactly one redeemer per Plutus purpose; map ordered spend, mint, cert, withdraw, vote, propose, then index; own entry = own redeemer | PROVEN: hasExactSetOfRedeemers, transTxRedeemers, Ord ConwayPlutusPurpose | no: it holds no script hash |
| 9 | Lower bound is NegInf or Finite, always closed; upper is PosInf closed or Finite open | PROVEN: Conway transValidityInterval, V1 Interval.hs | yes: only the finite start is read |
| 10 | Outputs have 4 fields; address = credential Constr 0 or 1 plus staking part; no Byron outputs | PROVEN: transTxOutV2, ByronTxOutInContext | yes: a matched winner is well formed |
| 11 | Sixteen fields in fixed order: inputs, reference inputs, outputs, fee, mint, certs, withdrawals, range, signatories, redeemers, data, id, votes, proposals, treasury, donation | PROVEN: V3 toPlutusTxInfo | yes, by position |
| 12 | Start time above 0 | ASSUMED (network start) | not used |
NOT guaranteed: redeemer and datum shape, the 28 bytes in an address, other scripts beside the lock, tokens in the lock, two locks with different staking halves.

## Is any remaining distinction a don't-care?
`valid.py` holds these facts as a predicate and builds a suite from contexts that pass it (redeemers map, mint, certificates and reference inputs filled in).
It does not check value conservation or fees.
- `mutate.py`: every subterm replaced by every variable in scope, constant, builtin and other subterm, if no larger. Agreement with the real contract
  on the valid suite: base 1767 bits, 11,998 mutants; ramosn 1750, 11,791; shared-lovelace form 1736, 11,920. **None that agrees is smaller**; the
  survivors (15, 7, 7) are the same size, and the same price or dearer apart from one unsafe marker below. `false => unit` among them is
  the same `core.py` gap, not a real survivor. One replacement at a time only.
- `needed.py`: each check taken out of the 1736 form, wrong answers of 2,500 valid contexts: one lock 78, whole address instead of credential 39,
  datum instead of credential 12, refund time 81, start = deadline 26, one award field 23, lovelace 168, key or script 6, signature 158, redeemer tag 1.
- `sweep.py`: 148 distinct files under 13,135 from all sessions, 1,500 valid contexts. Table cut at 45 rows. The 24 with 0 differences are
  other sessions' exact files, plus `r2-access/b-x1/INVALID-two-branch-unit.src`, which only passes because `core.py` lets `case` on unit have two branches.
- `order.py`: bindings reordered, 46 padding cases a form. Minimum 1750 (13,002) and 1736 (13,035, `order-0-1736.src`): padding is already 1 bit.
- `pairs2.py`: two replacements at once, target 1735 bits. Cut by its time limit: 3 of 12 near-misses, 26,973 pairs, no hit. Not evidence of absence.

## Impossible contexts in the shared generators
Of 3,000 undressed: 619 script input without redeemer, 489 signatories unsorted, 463 locks seeing different redeemers maps, 68 time 0, 5 other. No verdict
here depends on them. `range` as underpaid marker (3 lovelace less on 1767) passed my suite but fails 4 shared contexts; all 4 are ledger-valid, so it is UNSAFE.

## Ideas priced by hand, not built
- cred returning the whole credential: -58 bits in the reader, +66 to build Constr 0 [poster], +16 for the refund time: +24.
- One-lock check moved into the inputs' own reader: about +6, and it would have to skip the own input.
- Search result as the one-element list instead of the output: about 0, then the lovelace reader costs more.
- Award scrutinee as the raw field list, to skip `tailList`: saves 19, needs a wrapper that costs at least that.
- Poster's `true` or the inputs' `false` taken from a list already in scope: 12 bits against 11.

## Open
The 1736 form is 1 bit above a byte edge: 1735 bits at the same run time is 12,991. ramosn's 1750 needs 1743 for 12,958. Neither was found.
(The brief says 1744; `uplc.size` gives 221 bytes at 1744 and 220 at 1743.) `--full` and `ar measure` were not run, as nothing was under 13,002.
