#!/bin/bash
# queue5.sh STARTS..: at most LIMIT (a file) w17 searches at a time, older ones included, battery 30%+
cd "$(dirname "$0")"
running() { ps -Ao command | grep -cE '^\.\./\.\./(frozen|patched|frozen3|frozen4|frozen5)/search search .* w17[bcd]?-'; }
for s in "$@"; do
  while :; do b=$(pmset -g batt | grep -oE '[0-9]+%' | tr -d %); [ "$(running)" -lt "$(cat LIMIT)" ] && [ "$b" -ge 30 ] && break; sleep 15; done
  echo "$(date -u +%H:%M) start $s (battery $b%)"; ./run5.sh $s & sleep 5
done; wait; echo "$(date -u +%H:%M) all done"
for s in "$@"; do echo "== $s"; grep -E "^start|EXACT|TRIMMED|^END" real5/$s/log.txt | cut -c1-230; ls real5/$s/found; done
