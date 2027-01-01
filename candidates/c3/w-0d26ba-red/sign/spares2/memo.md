# Five spares: escrow skelA, swap g-maker, counter X1 and best-7905, shop best-6118

No hole in any of them. Numbers are in the .out files; `sha256` is of the hex text without a newline.

- `escrow_run.py attack|budget|mutants` runs `../../escrow` with skelA as the target, `pay_run.py` runs `../../pay/{s6230,s5935,c7859}` with the other four. Only the target, the output folder and the mutants change.
- `fuzz.py NAME` is mine: it takes transactions the organiser's contract allows and changes one to three things in each. `mismatch.py` compares engine.py with scalus on them.
- `full.sh` is `lab/c3/any.sh` on each.
- The first fuzz of X1 had engine.py and scalus disagreeing on 162 contexts. That was my script: it edited Data values in place, and they keep an old comparison key. They are rebuilt now, and the rerun has 0 disagreements.
- fuzz.py is weak on one rule: it misses skelA mutants that let the poster win. The escrow harness catches those.
- skelA differs from the organiser's on 16 contexts the ledger never makes: 6 with the start time marked open (theirs allows, skelA refuses), 10 with an output whose own constructor isn't 0 (skelA allows, theirs refuses).
- g-maker costs more than theirs with many outputs elsewhere (28.3% of the memory limit against 12.5% at 440 outputs) or many tokens. Both insist on being the only script in the transaction, so nothing can push that over the limit.
