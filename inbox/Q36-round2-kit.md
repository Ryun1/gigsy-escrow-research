# Q36: a testing kit for any reference contract

Session r2-kit. **The kit works on both contracts, with only a config file changed between them.** One result is not what was expected:
`candidates/round2/hand4.src` is not strictly exact (see "What it found").

## Use it

```
.venv/bin/python lab/r2/newconfig.py PATH/plutus.json round2      # new contract: writes configs/round2.py, to be read and corrected
.venv/bin/python lab/r2/check.py round2 FILE.src                  # price and quick test
.venv/bin/python lab/r2/check.py round2 FILE.src --full           # everything
.venv/bin/python lab/r2/price.py round2 FILE.src
.venv/bin/python lab/r2/crosscheck.py round2 FILE.src             # this evaluator against the judge's own machine
```

`lab/r2/README.md` has every step from the new `plutus.json` to the first checked candidate, and what must be changed by hand if the datum or redeemer changes shape.
Record and target come from `bin/probe-target` or the config.

**For blind agents:** the README is theirs. They must not open `lab/r2/selftest.py` or `lab/r2/MAINTAINER.md`, which name finished programs. Nothing else in `lab/r2/` does.

## Results

| Test | Expected | Result |
|---|---|---|
| Round 1, `--full` (383,544 transactions): `orch/final-g.src`, `exact-219-12702.src`, `public/ramosn-1941.src` | EXACT | all three EXACT, 0 differences |
| escrow2, `--full`: `round2/hand4.src` | EXACT | **EXACT EXCEPT FOR BUDGET** (below) |
| escrow2: hand4 with each of 6 checks removed, and the deadline off by one | caught | 7 of 7, quick test, 51 to 1,424 differences each on real transactions |
| `lead-b/HASHONLY-mix.src`, `orch/final-h.src` | caught | both, quick test, 37 differences each on real transactions |
| `n2-below/found/ZERO-13133--1767.src` | caught | can't be: the file holds only a comment. Its program, `UNSAFE-13133-range-marker.src`, is caught |
| every other `UNSAFE-*.src` in `candidates/` (290 at the time) | caught | 287 in the quick test; 3 show no difference (below) |
| Prices against `lab/cost.py`, 10 Round 1 programs | equal | award, bytes, bits, mem, cpu and steps all equal |
| Evaluator against the judge's machine: both references, `exact-219-12702`, `hand4` | equal | 0 disagreements in 3,364 runs each, and in 6,305 single-builtin and `case` tests |

Speed for one file, once the reference's answers are stored: quick 1 to 3 s. Full 63 s of processor time over 4 processes, which took 102 s at a machine load near 100; I had no
idle machine to time it on. The first full run on a contract takes longer (up to 6 minutes under the same load, with three files).

## What it found

- **`hand4.src` differs from its reference for a very large refund number.** The redeemer goes straight into `dropList`, whose price grows with the number. Past about 5.1 million the run needs
  more than the 10,000M cpu a transaction may use. The reference accepts any size. With 1,000,000,000 the judge's own machine counts 12.9M cpu for the reference and 1,957,005M for hand4.
  No money is at risk, but a judge that tries it would refuse the program. `fuzz2.py` missed it because `lab/uplc.py` has no budget limit.
- **Three files named UNSAFE look mislabelled:** `n2-branchless/UNSAFE-ram-d3-fused.src`, `n2-punning/UNSAFE-t-ins.src`, `n2-repair/UNSAFE-hit-UNSAFE-z-LKFV1-13223-1783-0.src`.
  No difference here in `--full`, nor in marker, samekey, extrafield, mapdatum, datumwinner, redeem, grid or redteam. Q33 also lists the first with 0 differences. All cost over 13,000, so nothing is lost.
- **`lab/uplc.py` differs from the judge in small ways** (not edited): `equalsByteString` on different lengths that fill the same number of 8-byte words costs a little less in the judge than there;
  and `lab/cost.py` gives the reference 1,182 bytes, not 1,193. Neither changes a Round 1 candidate I compared.
- My first version caught a missing own-input check only on impossible transactions. Awards that point at another input, and pay what that one holds, are now in the suites.

## Limits

- A new action, signer or payout rule needs a hand edit in `gen.py`; the README says where. Automatic coverage is only of what the config describes.
- Differences on transactions the chain can't produce are reported apart from the others.
- Signature, BLS, array and some Value builtins are missing. The kit stops and names the builtin.
- The judge accepts an empty list of the wrong type in three builtins. A node should refuse it, going by its types, and so does this kit. I haven't run one.
- The official judge (`bin/measure`) was not run: there is no new candidate here.

## Optimiser

`lab/r2/export.py` writes the test transactions with the reference's answers. `candidates/r2-opt/` is a copy of `r2-super` that reads those answers, so the reference may use builtins it doesn't know.
Tried on both contracts: `check` passes ramosn-1941, exact-219-12702 and hand4 and fails final-h; a 45-second `search` from hand4 ran and found nothing cheaper. Commands: `lab/r2/MAINTAINER.md`.
