#!/bin/bash
# sweep3.sh LIST LOG SECS ARGS..: chunk2.sh again and again, each time through slot.sh; when slot.sh wouldn't take a job (../ok.sh) it waits (slot.sh says 75 then, and the chunk hasn't begun, so nothing is marked)
cd "$(dirname "$0")"; while :; do until ../ok.sh; do sleep 20; done; ../slot.sh ./chunk2.sh "$@"; e=$?; [ $e = 0 ] && break; [ $e = 75 ] && sleep 20; [ $e = 1 ] || [ $e = 75 ] || exit $e; done
L=$1; O=$2; shift 3; echo "$L $*: $(grep -cF "| $* |" $O) shapes, $(grep -F "| $* |" $O | grep -c finished) finished, $(grep -F -A3 "| $* |" $O | grep -c ^FOUND) finds"
