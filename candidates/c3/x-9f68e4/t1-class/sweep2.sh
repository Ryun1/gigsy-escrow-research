#!/bin/bash
# sweep2.sh LIST LOG SECS ARGS..: chunk.sh again and again, each time through slot.sh
cd "$(dirname "$0")"; for i in $(seq 60); do ../slot.sh ./chunk.sh "$@"; e=$?; [ $e = 0 ] && break; [ $e = 75 ] && exit 75; done
L=$1; O=$2; shift 3; echo "$L $*: $(grep -cF "| $* |" $O) shapes, $(grep -F "| $* |" $O | grep -c finished) finished, $(grep -F -A3 "| $* |" $O | grep -c FOUND) finds"
