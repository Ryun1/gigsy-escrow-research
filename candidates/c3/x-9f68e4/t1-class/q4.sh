#!/bin/bash
# q4.sh: controls with everything open, each a whole shape: ours, k710, cl-K-b (or cheaper), v2-b with the signer limit; e716-gap and tom's without. Then all shapes under our best. Resumable
cd "$(dirname "$0")"; export X=core/p14; g(){ local n=$1 t=$2 N=$3; shift 3; local s=$(grep "^$n " all.txt); local st=$(cut -d'|' -f2 <<<"$s" | sed 's/^ //;s/ $//'); DEEP=16 ./parts.sh ctl4.log $N 140 "$n-$t" "$st" --par 8 --aref 4 --one --flat "$@" $(cut -d'|' -f3 <<<"$s"); }
g DK-xmz-h01 ours 1 --under 5086.72 --smem 6700 --lets 1
g NS-kgym-h10 k710 1 --under 5115.34 --smem 6700 --lets 1
g ES-sxny e716 1 --under 5090.11 --lets 1
./sweep2.sh all.txt s-all.log 60 --under 5086.705 --smem 6700 --lets 1
g CS-gym-h10 clKb 4 --under 5157.62 --smem 6700 --lets 1
g FS-sxny v2b 4 --under 5110.88 --smem 6700 --lets 1
g FS-sxny tom 4 --under 5000.39 --lets 2
