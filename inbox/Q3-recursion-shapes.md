# Q3: recursion shapes for find (refuted within the range measured)

105 generated scripts (7 fixpoint skeletons x 7 body/result conventions x 2 let orders, plus extras) and 5 by hand, priced with
`lab/cost.py`. Best is a tie at 12,856 (1719 bits, same program written another way); next 12,858. Nothing at or under 12,727.

- Two-argument test 13,069; one predicate 13,178; opening the value inside `find` 13,189; step function per search 13,393;
  two-phase walk 13,712; find own then search the rest 14,268.
- The flag `c` does three jobs: exactly-one-field check, switching on the double-lock check, choosing the result of a match.
  Dropping it needs a separate field check (about 35-47 bits). `candidates/r2-recur/return-h.src` drops it and accepts an extra
  redeemer field: unsafe.
- Fixpoint overhead is 86 bits; the double-lock check is 180 bits, 104 of them the two credential paths.
- Safety: one file per family, 3,000 fuzz transactions, 0 differences except `return-h`. redeem, marker, grid and the judge were
  not run, as nothing was cheaper. The chained inputs/outputs/signers walk was reasoned about, not built.

Tools for others: `candidates/r2-recur/gen.py`, `stitch.py` (shared patterns), `nodeprof.py FILE` (bits and steps per node).
