#!/bin/bash
# sweep.sh KEPT LO HI SECS TOTAL NAME..: wide.sh on each run/NAME.src, log in run/NAME-kKEPT-HI.log
cd "$(dirname "$0")"; k=$1; lo=$2; hi=$3; s=$4; t=$5; shift 5
for n in "$@"; do l=${n%%.*}; ./wide.sh $l run/$n.src --kept $k --lo $lo --hi $hi --secs $s --total $t > run/$n-k$k-$hi.log 2>&1; echo "$n k$k $lo-$hi: $(grep -c COMPLETE run/$n-k$k-$hi.log) complete, $(tail -1 run/$n-k$k-$hi.log)"; grep -h FOUND run/$n-k$k-$hi.log | cut -c1-60; done
