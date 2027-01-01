#!/bin/bash
# t.sh NAME..: price, wrong answers and the batch test of NAME.src
cd /Users/xxxx/auto-research/gigsy-escrow-research; N=candidates/c3/x-f4d10f/owner-two
for n in "$@"; do echo "== $n: $(lab/c3/moves.sh owner $N/$n.src --check 2>&1 | tail -1)"; .venv/bin/python lab/r2/tohex.py $N/$n.src >/dev/null && .venv/bin/python candidates/c3/w-0d26ba-orch/batch.py owner $N/$n.hex | tail -1; done
