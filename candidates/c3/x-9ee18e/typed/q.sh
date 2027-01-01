#!/bin/bash
# q.sh LOG JOBS: every line "NAME UNDER SECS ARGS.." of JOBS as one job through the slot, one after another; lines whose NAME UNDER ARGS already stand in LOG are skipped
cd "$(dirname "$0")"; export X=${X:-bin/v12}; L=$1
while read -r n u s a; do [ -z "$n" ] && continue; k="== $n under $u, $s s $a"; grep -qxF "$k" "$L" 2>/dev/null && continue; ../../x-398a15/slot.sh ./run.sh $n $u $s $a >> "$L" 2>&1; done < "$2"; echo "ALL DONE" >> "$L"
