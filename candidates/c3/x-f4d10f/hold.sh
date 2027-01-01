#!/bin/bash
# hold.sh SECS ["2"]: takes both slots (or the ones named) as they come free and keeps them for SECS from now
D="$(cd "$(dirname "$0")" && pwd)/.slots"; end=$(( $(date +%s) + $1 )); got=""
trap 'for i in $got; do rm -f "$D/$i/pid"; rmdir "$D/$i" 2>/dev/null; done' EXIT
slots=${2:-"1 2"}
while [ "$(date +%s)" -lt "$end" ]; do
  for i in $slots; do case " $got " in *" $i "*) ;; *) mkdir "$D/$i" 2>/dev/null && { echo $$ > "$D/$i/pid"; got="$got $i"; echo "$(date -u +%H:%M:%S) holding slot $i"; };; esac; done
  sleep 0.3; done; echo "$(date -u +%H:%M:%S) released"
