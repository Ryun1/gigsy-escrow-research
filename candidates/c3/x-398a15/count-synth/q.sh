#!/bin/bash
# q.sh NAME ARGS..: one search in a shared slot, log in logs/NAME.log
cd "$(dirname "$0")"; mkdir -p logs; n=$1; shift; { echo "== synth $*"; date; ./run.sh 540 "$@"; echo "exit $?"; date; } > logs/$n.log 2>&1
