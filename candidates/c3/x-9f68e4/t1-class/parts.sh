#!/bin/bash
# parts.sh LOG N SECS NAME 'START' ARGS..: one search cut in N parts, each through slot.sh; parts LOG has as finished are skipped, so it can be stopped and started again. DEEP: the depth at which it's cut (default 14)
cd "$(dirname "$0")"; L=$1; N=$2; S=$3; n=$4; s=$5; shift 5; X=${X:-core/p10}; touch "$L"
for i in $(seq 0 $((N-1))); do grep -q "^## $n $i/$N .*finished" "$L" && continue
  r=$(../slot.sh $X "$s" "$@" --secs "$S" --split "${DEEP:-14}" --part "$i/$N" --show 3 | cut -c1-900); [ -z "$r" ] && exit 75; echo "## $n $i/$N $r" >> "$L"; done
echo "$n: $(grep "^## $n .*/$N .*finished" "$L" | awk '{print $3}' | sort -u | wc -l | tr -d ' ') of $N parts finished; finds: $(grep -A3 "^## $n .*/$N " "$L" | grep -c FOUND)"
