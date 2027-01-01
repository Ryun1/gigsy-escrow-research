#!/bin/bash
cd "$(dirname "$0")/../../../.." || exit 1; O=candidates/c3/x-9f68e4/orch
for n in "$@"; do f=$O/$n.src; echo "$n $(lab/c3/moves.sh two-of-three $f --check | tail -1)"; .venv/bin/python lab/r2/tohex.py $f >/dev/null && .venv/bin/python candidates/c3/x-398a15/two2/batch3.py two-of-three $O/$n.hex | grep hex | cut -c1-230 | sed 's/^/    /'; done
