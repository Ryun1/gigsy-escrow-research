#!/bin/bash
# slot.sh COMMAND..: runs a heavy command (over ~10 seconds of CPU) in one of 2 shared slots, niced. Refuses on battery (exit 75): do thinking work instead and try later.
D="$(cd "$(dirname "$0")" && pwd)/.slots"; mkdir -p "$D"
while :; do
  b=$(pmset -g batt); c=$(grep -oE '[0-9]+%' <<<"$b" | head -1 | tr -d %)
  { grep -q "AC Power" <<<"$b" && { [ "${c:-0}" -ge 40 ] || grep -qE '; (charging|charged|finishing charge)' <<<"$b"; }; } || { echo "slot.sh: battery at ${c}% and not charging, heavy work is on hold"; exit 75; }
  for i in 1 2; do
    p=$(cat "$D/$i/pid" 2>/dev/null); [ -n "$p" ] && ! kill -0 "$p" 2>/dev/null && { rm -f "$D/$i/pid"; rmdir "$D/$i" 2>/dev/null; }
    [ -z "$p" ] && [ -n "$(find "$D/$i" -maxdepth 0 -mmin +1 2>/dev/null)" ] && rmdir "$D/$i" 2>/dev/null   # taken over a minute ago by something that died before it wrote its pid
    if mkdir "$D/$i" 2>/dev/null; then echo $$ > "$D/$i/pid"; trap 'rm -f "$D/$i/pid"; rmdir "$D/$i" 2>/dev/null' EXIT; nice -n 10 "$@"; exit $?; fi
  done; sleep 3
done
