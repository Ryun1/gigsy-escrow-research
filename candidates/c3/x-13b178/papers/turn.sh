#!/bin/bash
# turn.sh LOG NAME FILE.src LIMIT: modes.sh in one turn of the shared queue
cd "$(dirname "$0")"; L=$1; shift; ../../x-398a15/slot.sh ./modes.sh "$@" > $L 2>&1; echo "exit $?" >> $L
