#!/bin/bash
# chunk.sh LIST LOG SECS ARGS..: goes through LIST for at most 4.5 minutes; shapes LOG already has with the same arguments are skipped. Exit 1: there's more to do
cd "$(dirname "$0")"; L=$1; O=$2; S=$3; shift 3; touch "$O"; t0=$SECONDS
for n in $(cut -d' ' -f1 "$L"); do grep -qF "## $n | $* |" "$O" && continue; [ $((SECONDS-t0+S)) -gt 285 ] && exit 1
  r=$(./run.sh "$L" "$n" --par 8 --aref 4 ${OPT---one --flat} --secs "$S" --show 3 --wrongs 0 "$@" | cut -c1-900); echo "## $n | $* | $r" >> "$O"; done; exit 0
