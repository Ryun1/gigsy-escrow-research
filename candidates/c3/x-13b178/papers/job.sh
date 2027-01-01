#!/bin/bash
# job.sh LOG NAME FILE.src [options]: one turn in the shared queue, output in LOG
cd "$(dirname "$0")"; L=$1; shift; ../../x-398a15/slot.sh ./lazy.sh "$@" > $L 2>&1; echo "exit $?" >> $L
