#!/bin/bash
# q.sh LOG "kind name name.." .. : run several tests one after another through the queue
cd /Users/xxxx/auto-research/gigsy-escrow-research; log=candidates/y10/$1; shift; : > $log
for x in "$@"; do set -- $x; k=$1; shift; L=""; for f in "$@"; do L="$L candidates/y10/$f.src"; done
echo "== $k $* $(date -u +%H:%M:%S)" >> $log; candidates/y0/run.sh $k $L >> $log 2>&1; done; echo "done $(date -u +%H:%M:%S)" >> $log
