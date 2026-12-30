# For maintainers

Not for anyone designing from scratch: this points at finished programs.

## Proving the kit

    .venv/bin/python lab/r2/selftest.py

Runs the known-good and known-bad files, the escrow2 program with each check removed in turn, and compares prices with `lab/cost.py`.

## Running the optimiser on a new reference

The optimiser is `candidates/r2-opt/`, a copy of `candidates/r2-super/` with two changes: it takes the reference's answers from the exported files, so the
reference may use builtins it doesn't know, and it takes any number of priced awards.

    cd candidates/r2-opt && cargo build --release && cd ../..                               # once
    .venv/bin/python lab/r2/export.py round2 data/scratch/opt-round2 SEED.src [MORE.src]    # cases, answers and seeds.tok
    cd data/scratch/opt-round2
    ../../../candidates/r2-opt/target/release/superopt check seeds.tok
    ../../../candidates/r2-opt/target/release/superopt search seeds.tok $(( $(date +%s) + 600 )) 4 12 0.3 1 mytag

- `search` takes: seeds, end time (Unix seconds), threads, temperature, share of wild edits, random seed, tag. It writes finds to `found/`.
- It needs at least one seed that passes `check`. It improves a design; it doesn't invent one.
- Always run `check.py --full` on what it finds. It does not know the execution budget, leaves out integers over 64 bits, and accepts malformed Values that a node refuses.
- Its search moves use the builtins listed in `src/term.rs` (`BN`). A seed that uses another one stops it.
