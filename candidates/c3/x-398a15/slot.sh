#!/bin/bash
# slot.sh COMMAND..: runs a heavy command (over ~10 seconds of CPU) in one of 2 shared slots, niced, first come first served. On battery one slot only, and refuses under 35% (exit 75): do thinking work instead and try later.
D="$(cd "$(dirname "$0")" && pwd)/.slots"; mkdir -p "$D/line"
W="$D/line/$(perl -MTime::HiRes=time -e 'printf "%.3f",time')-$$"; : > "$W"   # a ticket: empty while waiting, written to once it has a slot
while :; do
  [ -n "$(find "$D/pause" -mmin -10 2>/dev/null)" ] && { sleep 10; continue; }  # touch .slots/pause: nothing new starts for 10 minutes
  b=$(pmset -g batt); c=$(grep -oE '[0-9]+%' <<<"$b" | head -1 | tr -d %)
  n="1 2"; grep -q "AC Power" <<<"$b" || n=1   # on battery one slot, down to 35% (Ryan, 31 Dec 12:50 UTC: "just continue, ill plug in when needed")
  { [ "${c:-0}" -ge 35 ] || { grep -q "AC Power" <<<"$b" && grep -qE '; (charging|charged|finishing charge)' <<<"$b"; }; } || { echo "slot.sh: battery at ${c}% and not charging, heavy work is on hold"; exit 75; }
  first=; for w in "$D"/line/*; do [ -s "$w" ] && continue; kill -0 "${w##*-}" 2>/dev/null && { first=$w; break; }; echo dead > "$w"; done; [ "$first" = "$W" ] || { sleep 2; continue; }
  for i in $n; do
    p=$(cat "$D/$i/pid" 2>/dev/null); [ -n "$p" ] && ! kill -0 "$p" 2>/dev/null && { rm -f "$D/$i/pid"; rmdir "$D/$i" 2>/dev/null; }
    [ -z "$p" ] && [ -n "$(find "$D/$i" -maxdepth 0 -mmin +1 2>/dev/null)" ] && rmdir "$D/$i" 2>/dev/null   # taken over a minute ago by something that died before it wrote its pid
    if mkdir "$D/$i" 2>/dev/null; then echo $$ > "$D/$i/pid"; echo used > "$W"; trap 'rm -f "$D/$i/pid"; rmdir "$D/$i" 2>/dev/null' EXIT; nice -n 10 "$@"; exit $?; fi
  done; sleep 3
done
