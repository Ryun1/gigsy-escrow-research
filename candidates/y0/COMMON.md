# Additions to candidates/x0/BRIEF.md for y1 to y8

Read `candidates/x0/BRIEF.md` first: everything in it holds, with yN in place of xN. Differences:
- Test with `candidates/y0/run.sh price|check|full|judge FILE.src..`: it queues checks two at a time. Pricing is instant; checks may wait.
- `.venv/bin/python candidates/y0/bits.py FILE.src 40` prints the size of every subterm over 40 bits. `candidates/r2-cross/prof.py FILE.src` prints evaluations per node.
- `--full` recently gained a suite ("output parts in the redeemer") because it used to pass an unsafe program. Re-run anything checked before 22:45 UTC on 28 December.
- Finished independent designs you may read and take parts from: r2-cross/best.src 11,253, r2-blind-a3/best.src 11,307, r3-orch/posted-11472.src, r2-blind-a1/j.src 12,077, r2-blind-a4/a4-best.src 12,174, public/r2-odinfree-12236.txt, r2-blind-a2/d9.src 12,446 (all under candidates/).
- Another session runs X1 to X10 (themes listed in state/entries/Q43 to Q52). Keep to your own theme.
- Finishing time: 00:20 UTC. A memo with honest negative results is worth more than a claim you didn't test.
- Two useful facts. The base has 7 spare bits, so 2 bits less is worth a byte (44), then 8 bits a byte. The last step `case R error unit` accepts true, 1 and []; `case R unit` accepts false and 0.

## Update, 22:55 UTC
- **New baseline: 11,153**, `candidates/y0/base-11153.src` (192 bytes, 1519 bits, 1 spare, 294.8 steps). It crosses 11,253 with a3. Now wanted: exact and under 11,040, or a new shape. Saving 8 bits is worth a byte (44). `candidates/r2-cross/y5.src` is 11,162 with 2 bits fewer.
- check.py calls it "EXACT on everything the chain can produce": it differs only on refunds with an empty redeemers map. That can't happen, because every spend of the lock has an entry there. That verdict is acceptable for this reason only; read the listed differences each time.
- Keep commands short. Price several files in one call. When you have independent checks, start them in the same tool call: the queue runs two at once and stops the machine being swamped, so don't go round it. Make your own test and measuring scripts finish in about a minute unless a reliable answer needs longer. Run long searches in the background, in pieces that save their results.
- Don't skip or shrink any test to save time: quick check, then full and judge for anything cheaper than the baseline.

## Update, 23:25 UTC
- **Best is now 11,124**: `candidates/y6/s2.src` (188 bytes, 1484 bits, 4 spare, 312 steps). `candidates/y6/s1.src` is 11,133 with 1481 bits: 2 bits less gives 11,089. `candidates/y0/research/n4.src` is 11,124 with 1527 bits and 282 steps. Target: under 11,000.
- s1 and s2 open the range's lower bound on every path and build [NoDatum, None] as `mkCons (constrData tag extra) closure-tail`; the award ends in bare `#tailList`, which eats the redeemers map. Memo: inbox/Q58-y6.md.
- New test suite since 23:21 UTC: "a script stored on the lock". Taking [None] from the locked output is wrong. Re-check anything tested earlier.

## Update, 29 Dec 00:00 UTC
- **Fast exactness check, no queue:** `bash candidates/x0/fast/fast.sh FILE.src..` from the repo root, about 8 s a program on about 150,000 transactions, all kit suites and known traps (made by session 24830). Use it instead of `run.sh check`. It is a screen: a file to be posted still needs `run.sh full` and `run.sh judge`.
- **Best is 11,038** (`candidates/y0/mix/h/c11.src`, c3; c2 and c10 are 11,047 with 2 bits fewer). 11,124 is posted and public, so the target is **10,900**.
- **Limits of the fast check (29 Dec):** it silently misjudges any `constr` with two or more fields, in both directions; it stops at builtins it doesn't know (ifThenElse) and at any Data constant except 82d87980d87a80, and then later files in the batch are unjudged. Use `run.sh check` for those.
- **Fast check, later the same night: multi-field `constr` now runs too (compared with the kit engine). It does not model the budget and stops a run after 6,000 steps.**
- **Fast check fixed, 29 Dec 00:02 UTC:** each file now gets one line, `0 WRONG`, `WRONG` or `NOT CHECKED` with the reason. ifThenElse works. A `constr` with two or more fields, unknown builtins and other Data constants are reported as NOT CHECKED: use `run.sh check` for those. The old "program N:" lines are gone. Verdicts on multi-field `constr` programs from before 00:02 are void.
- **Fast check, 29 Dec about 00:57 UTC (reported by session 24830, not tested by us):** programs its evaluator can't run (serialiseData, Value and byte builtins, arithmetic, other constants, force/delay) now go to the kit's own engine on 24,161 stored transactions, 10 to 20 s a file. That is a smaller set than the 150,000 for ordinary programs, so follow it with `run.sh check` and `candidates/y1/trap2.py`. In .src, force is `(! x)` and delay is `(~ x)`.
