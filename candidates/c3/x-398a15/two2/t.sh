#!/bin/bash
# t.sh NAME..: price, wrong answers, and the batch check, for programs in this folder
cd "$(dirname "$0")/../../../.." || exit 1; X=candidates/c3/x-398a15/two2
for n in "$@"; do f=$X/$n.src; echo "$n $(lab/c3/moves.sh two-of-three $f --check | tail -1)"; .venv/bin/python lab/r2/tohex.py $f >/dev/null && .venv/bin/python candidates/c3/w-0d26ba-orch/batch.py two-of-three $X/$n.hex | grep hex | cut -c1-230 | sed 's/^/    /'; done
