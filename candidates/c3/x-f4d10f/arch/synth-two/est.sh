#!/bin/bash
# est.sh BIN LIST NAME [ARGS]: about how many choices (millions) a shape takes in all, from 12 random parts of 1009 cut at depth 14
cd "$(dirname "$0")"; X=$1; F=$2; n=$3; shift 3; b=$(./one.sh $X $F $n --split 14 --part 1009/1009 "$@"| awk '{print $1;exit}'); s=0; cut=0
for i in 7 83 191 244 333 402 511 597 640 733 851 977; do o=$(./one.sh $X $F $n --split 14 --part $i/1009 --secs 3 "$@"| head -1); s=$((s+${o%% *}-b)); grep -q CUT <<<"$o" && cut=$((cut+1)); done
echo "$n $((s/12*1009/1000000)) $cut"
