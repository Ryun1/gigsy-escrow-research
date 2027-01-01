#!/bin/bash
# long.sh NAME UNDER ARGS..: one search to the end, in stretches of 10 minutes. Every stretch takes the slot by itself and gives it back, so others get their turn in between: call long.sh itself WITHOUT slot.sh. With the battery under 35% it waits 10 minutes and asks again.
cd "$(dirname "$0")"; echo "== $*" >> long.log
while :; do ../../x-398a15/slot.sh ./stretch.sh "$@" < /dev/null; c=$?; case $c in 10) ;; 75) sleep 600;; *) exit $c;; esac; done
