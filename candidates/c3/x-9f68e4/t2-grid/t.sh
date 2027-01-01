#!/bin/bash
# t.sh NAME..: price, --check, batch.py for each
cd "$(dirname "$0")"; R=$(cd ../../../..; pwd); P=$R/.venv/bin/python
for n in "$@"; do $P p.py $n.src; $P $R/lab/r2/tohex.py $PWD/$n.src >/dev/null; $P $R/candidates/c3/x-398a15/two2/batch3.py two-of-three $n.hex 2>&1 | grep hex | cut -d'|' -f1-3 | cut -c1-240 | sed 's/^/     /'; done
