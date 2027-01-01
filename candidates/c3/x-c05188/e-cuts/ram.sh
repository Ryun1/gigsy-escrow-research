#!/bin/bash
# ram.sh: ramosn's 10,215 (our live escrow with #headList named), two kept pieces, one run at a time. 1,468 bits: up to 1,471 it needs less run, 1,463 is 5 less.
cd /Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3; F=$PWD/coord-f46f26/repair/two/ram.src
r(){ t=$1; shift; coord-f46f26/repair/parts2.sh escrow $F c05188-ram-$t "$@" --slack 3 --below 10173.0 | sed "s#^.*/out/#ram $t #"; }
r t1 --kept 2 --lo 4 --hi 23 --secs 8 --total 57; r t2 --kept 2 --lo 24 --hi 30 --secs 12 --total 57; r t3 --kept 2 --lo 31 --hi 36 --secs 15 --total 57; r h1 --kept 3 --lo 4 --hi 22 --secs 8 --total 57; echo DONE
