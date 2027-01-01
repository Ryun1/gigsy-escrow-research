#!/bin/bash
# sweep.sh SECS FILE.src..: clean.sh on each, one after another, a log beside each; files already done are skipped
cd "$(dirname "$0")"; t=$1; shift
for f in "$@"; do l=${f%.src}.log; grep -q "^end" $l 2>/dev/null || ./clean.sh $PWD/$f --secs $t --width 60 > $l 2>&1; done
