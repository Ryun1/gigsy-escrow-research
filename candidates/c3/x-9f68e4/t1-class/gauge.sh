#!/bin/bash
# gauge.sh LIST NAME ARGS..: about how many millions of choices a shape takes under 5,086.72 with the signer limit (3 parts of 1000, 1.5 s each at most)
cd "$(dirname "$0")"; export X=${X:-core/p10}; L=$1; n=$2; shift 2; r(){ ./run.sh $L $n --smem 6700 --par 8 --aref 4 --one --flat --under 5086.72 --split ${D:-16} "$@" | head -1; }
b=$(r --part 1000/1000 --secs 3 "$@"); s=0; c=0; for i in 101 507 903; do o=$(r --part $i/1000 --secs 2 "$@"); s=$((s+${o%% *}-${b%% *})); grep -q CUT <<<"$o" && c=$((c+1)); done; grep -q CUT <<<"$b" && c="base"
echo "$n base ${b%% *} whole $((s/3/1000)) M cut $c"
