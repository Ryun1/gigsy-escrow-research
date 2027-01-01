#!/bin/bash
# resume.sh PID: once PID (the first sweep's shell) has ended, runs left1.txt and left2.txt to the end, waiting for mains power whenever slot.sh refuses (exit 75). touch stop to end it
cd "$(dirname "$0")" || exit 1; while kill -0 "$1" 2>/dev/null; do sleep 10; done
go() { while :; do ./sweep.sh "$1" "$2" "$3" >/dev/null 2>&1; r=$?; [ $r = 75 ] || return $r; until pmset -g batt | grep -q "AC Power"; do sleep 60; done; sleep 20; done; }
go left1.txt sweep.log loopdp; echo "first $?"; go left2.txt sweep2.log loopdp2; echo "second $?"
for f in sweep.log sweep2.log; do echo "$f: $(grep -c '^NOTHING' $f) nothing, $(grep -c 'CUT OFF' $f) cut off, $(grep -c finished $f) finished, $(grep -c '^## ' $f) lines"; done
