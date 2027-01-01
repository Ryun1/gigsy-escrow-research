#!/bin/bash
# all.sh: every line below through turn.sh, one slot job at a time, the first 7 (swap, controls) on battery too, the rest only on mains power. Done lines are listed in log/end
cd "$(dirname "$0")" || exit 1; touch log/end
k=0; while read -r s n t p; do k=$((k+1)); [ -z "$s" ] && continue; grep -qx "$s $p" log/end && continue
  while :; do until { [ $k -le 7 ] && ../ok.sh; } || pmset -g batt | grep -q "AC Power"; do sleep 60; done; ../slot.sh ./turn.sh "$s" "$n" "$t" "$p" > /dev/null 2>&1 < /dev/null; [ $? = 75 ] || break; sleep 60; done
  echo "$s $p" >> log/end; echo "$(date -u +%H:%M) $s $p"; grep -H '^made' log/$s.* | sed 's|^log/||' | cut -c1-140
done < jobs.txt
