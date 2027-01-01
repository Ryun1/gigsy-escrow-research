#!/bin/bash
# sweep.sh BEAT SECS FORMS..: every form in turn; a form whose log says "finished" is skipped, so it can be stopped and started
cd "$(dirname "$0")"; mkdir -p logs; B=$1; S=$2; shift 2
for f in "$@"; do L=logs/$B-$f.log; grep -q finished "$L" 2>/dev/null && continue
  { echo "== $f under $B"; date; ./run.sh 540 --w "$f" --beat "$B" --step 1000 --secs "$S" --show 12 --hist; date; } > "$L" 2>&1
  grep -q "^bound" "$L" && ! grep -q "OVER THE LIMIT" "$L" && echo finished >> "$L"; done
