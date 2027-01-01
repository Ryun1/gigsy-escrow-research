#!/bin/bash
# bq.sh LOG JOBS: JOBS holds lines "NAME UNDER SECS ARGS.."; a line "--" ends a bundle. Each bundle is one job in the slot (keep it under 5 minutes). Lines already in LOG are skipped.
cd "$(dirname "$0")"; export X=${X:-bin/v24}
if [ "$1" = -b ]; then L=$2; while read -r n u s a; do [ -z "$n" ] && continue; k="== $n under $u, $s s $a"; grep -qxF -- "$k" "$L" 2>/dev/null && continue; ./run.sh $n $u $s $a >> "$L" 2>&1; done < "$3"; exit; fi
L=$1; J=$2; i=0; T=$(mktemp -d "${TMPDIR:-/tmp}/bq.XXXX")
while :; do i=$((i+1)); awk -v i=$i 'BEGIN{b=1} /^--$/{b++;next} b==i' "$J" > "$T/b"; [ -s "$T/b" ] || break; ../../x-398a15/slot.sh ./bq.sh -b "$L" "$T/b"; done; echo "ALL DONE" >> "$L"
