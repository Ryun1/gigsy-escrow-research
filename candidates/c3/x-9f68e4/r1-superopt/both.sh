#!/bin/bash
# both.sh TAG NAME FILE W: one slot job, at most 5 minutes of processor time: dropped checks at weight 33, then every break at weight W. Logs step/TAG-guard.log, step/TAG-all.log
D="$(cd "$(dirname "$0")" && pwd)"; export MEND=mend-v1; T=$1; N=$2; F=$3; W=$4
"$D/mend.sh" "$N" "$F" --guard --min 4 --max 250 --w 33 --each 0.8 --slack 12 --secs 90 > "$D/step/$T-guard.log" 2>&1
"$D/mend.sh" "$N" "$F" --min 4 --w "$W" --each 0.3 --slack 12 --secs 200 > "$D/step/$T-all.log" 2>&1
