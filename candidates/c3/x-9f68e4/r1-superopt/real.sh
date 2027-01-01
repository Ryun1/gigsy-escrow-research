#!/bin/bash
# real.sh TAG NAME FILE [mend options]: one run of at most 280 s of processor time in a slot; log in real/TAG.log
D="$(cd "$(dirname "$0")" && pwd)"; mkdir -p "$D/real"; T=$1; shift; "$D/../slot.sh" "$D/mend.sh" "$@" --secs 280 > "$D/real/$T.log" 2>&1; echo "$T: $(tail -n1 "$D/real/$T.log" | cut -c1-260)"
