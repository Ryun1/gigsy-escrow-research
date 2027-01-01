#!/bin/bash
# check.sh FILE.src..: everything a find has to pass
cd "$(dirname "$0")/../../../../.." || exit 1; PY=.venv/bin/python; W=candidates/c3/w-0d26ba-orch
for f in "$@"; do h=${f%.src}.hex; echo "== $f"; lab/c3/moves.sh two-of-three "$f" --check | tail -1; $PY lab/r2/tohex.py "$f" >/dev/null; $PY $W/batch.py two-of-three "$h" | grep -v '^theirs' | cut -c1-200
  for r in 0 1 2; do $PY candidates/c3/two-of-three/w2-0d26ba/batch_row.py $r two-of-three "$h" | grep -v -e '^theirs' -e '^--' | cut -c1-160; done; node --no-warnings --import ./third_party/Gigsy-round3/scripts/ts-hooks.mjs $W/people.mjs two-of-three "$h" | cut -c1-300; $PY candidates/c3/x-f4d10f/arch/synth-two/attack.py "$f"; done
