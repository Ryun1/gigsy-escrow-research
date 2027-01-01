#!/bin/bash
# clean.sh FILE.src [SECS=60] [WIDTH] [OPTIONS]: moves.sh for the owner with the batch budget as part of the price (clean/ is lab/c3/moves with `extra` in run.rs)
cd "$(dirname "$0")/../../../.."; S=candidates/c3/x-398a15/small; f=$1; shift; .venv/bin/python lab/c3/cases.py tok $f || exit 1
exec $S/clean/target/release/moves lab/c3/work/owner.cases ${f%.src}.tok "$@" --miss $S/miss.cases
