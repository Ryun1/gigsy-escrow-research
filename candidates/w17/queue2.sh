#!/bin/bash
# queue2.sh CHECK_OUTPUT STARTS..: wait for the build comparison, need three equal hashes, then two w17 searches at a time (battery 30%+)
cd "$(dirname "$0")"; out=$1; shift
while [ "$(grep -cE "^[0-9a-f]{64}  -$" "$out")" -lt 3 ]; do sleep 5; done
h=$(grep -E '^[0-9a-f]{64}  -$' "$out"); [ "$(echo "$h" | wc -l)" -eq 3 ] && [ "$(echo "$h" | sort -u | wc -l)" -eq 1 ] || { echo "BUILDS DIFFER, nothing started"; echo "$h"; exit 1; }
echo "three builds agree"
running() { ps -Ao command | grep -cE '^\.\./\.\./(frozen|patched)/search search .* w17b?-'; }
for s in "$@"; do
  while :; do b=$(pmset -g batt | grep -oE '[0-9]+%' | tr -d %); [ "$(running)" -lt 2 ] && [ "$b" -ge 30 ] && break; sleep 15; done
  echo "$(date -u +%H:%M) start $s (battery $b%)"; ./run2.sh $s & sleep 5
done; wait; echo "$(date -u +%H:%M) all done"
for s in "$@"; do echo "== $s"; grep -E "^start|EXACT|TRIMMED|^END" real2/$s/log.txt | cut -c1-230; ls real2/$s/found; done
