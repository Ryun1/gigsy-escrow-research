#!/bin/bash
# rturn.sh LOG NAME WRONG.src LIMIT: repair.sh in one turn of the shared queue
cd "$(dirname "$0")"; L=$1; shift; ../../x-398a15/slot.sh ./repair.sh "$@" > $L 2>&1; echo "exit $?" >> $L
