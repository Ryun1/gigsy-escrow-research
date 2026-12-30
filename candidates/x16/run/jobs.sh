#!/bin/bash
# jobs.sh FILE: run each line of FILE through go.sh, all at once, then sum up
cd "$(dirname "$0")"; n=(); while read -r -a l; do [ -n "${l[0]}" ] || continue; n+=("${l[0]}"); sh ./go.sh "${l[@]}" & done < "$1"; wait; sh ./sum.sh "${n[@]}"; for x in "${n[@]}"; do grep -HE 'FOUND|REPAIR' "$x.log"; done | cut -c1-400 | head -40
