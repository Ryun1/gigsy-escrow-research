# Q12: one traversal for two jobs (session n1-automaton)

Verdict: refuted within the shapes built. Best safe merged-search candidate 13,170 (+314); target 12,727.
No file reached 12,856, so `--full`, the judge and `ar measure` were not run. All results are the lab price plus the quick
differential test (2,896 transactions). All files are HASH-ONLY in check.py, like the record itself.

| file in candidates/n1-automaton | shape | award | bits | steps | quick diffs |
|---|---|---|---|---|---|
| (record gigsy-217) | three `find` calls | 12,856 | 1719 | 352 | 0 |
| V1c-forced-flag | outputs check forced as the signer search's flag argument | 13,170 | 1759 | 364 | 0 |
| V5-steps | one walker, a step function per list, signer answer reused by both paths | 13,461 | 1843 | 336 | 0 |
| V4-field-offsets | walker over the tx field list by offset (0, 2, 8) | 13,672 | 1883 | 334 | 0 |
| V8-step-chain | a paid output starts the signer walk | 13,701 | 1883 | 338 | 0 |
| UNFINISHED-V7-product | outputs and signers walked together | 14,188 | 1971 | 337 | 369 |
| V6-inputs-then-signers | the input hit re-enters the loop on signers, then returns its output | 14,413 | 1963 | 379 | 0 |
| V2-reenter | a paid output re-enters the same loop on signers, k v c as loop state | 15,131 | 2083 | 381 | 0 |

V7 has no refund path; its 369 differences are all valid refunds it refuses. It is already 1,332 over without one.

## Why merging loses (hand count)
- A call `case LIST [find k v c]` has only 30 bits of its own (case 6, `find` 12, three apps 12). The rest of the signer
  call's 97 bits is the list, key, target and flag, which any merged walk must still be given.
- Its run time without the comparison and `[f0 datum]` is about 250 lovelace (estimate), of which about 150 is entering the
  call and the fixpoint. So a perfect merge saves at most about 165 + 150 = 315 lovelace before any glue.
- Changing job inside the loop makes k, v, c loop state: about +48 bits at the start, +48 at the recursion, +12 lambdas,
  and the re-entry still names the new list, k, v and c, so it costs as much as the call it replaces.
- Walking two lists together needs both step bodies written out: +252 bits.
- The record already chains two searches for free: `equalsData (outputs result) (signers result)` is the self-award check
  and also forces both searches. There is no separate "and" to remove.
- An empty-list branch that moves to the next list means "found in A or B". The contract needs "A and B", so it cannot be used.
- A flag chosen by the self-award boolean would need three branches. The lab evaluator refuses a `case` on a bool with three,
  so that version failed every award and was deleted. Job numbers (`constr n []`) work but lose the nil check on extra fields.

## Not exhaustive
Each shape was written once by hand, with no let-order or padding sweep. A sweep moves a candidate by a few bytes, not by the
40 bits or more each one is behind. Generator: `candidates/n1-automaton/gen.py`.
