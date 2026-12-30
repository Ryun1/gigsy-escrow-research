# Q4: field access and opening the context (refuted within the range measured)

Nothing beat the record (12,856) or the best exact version (13,135), which this agent also reached separately
(`candidates/r2-access/exact/best-13135.src`, 0 differences in seven tests; judge not run on this file).

Plumbing is about 44% of the record: f0 and f1 are 467 bits and 14.2 calls an award, about 3,760 lovelace; opening ctx, red, tx and outputs
is 300 bits, about 1,985. Thirteen accessor swaps on the exact base cost 13,187 to about 14,011. About 85,000 variants on the old base and
4,608 combinations on the exact one found nothing cheaper. These prices assume ideal padding, so real ones are equal or higher.

- Unsafe: `find` returning the whole input and output (drops the one-field check); `#dropList` as the redeemer opener (by reasoning).
- Tool bug: `candidates/auto/core.py` lets `case` on `unit` have two branches, which gives false wins. Fixed copy: `candidates/r2-access/beam/core.py`.
- A real gain needs fewer field reads, so a different algorithm, not a better accessor.
