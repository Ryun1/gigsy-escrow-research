#!/bin/bash
# q3.sh: controls with everything open: k710 and v2-b with the limit, tom's without
cd "$(dirname "$0")"; export X=core/p13; g(){ local l=$1 n=$2; shift 2; local s=$(grep "^$n " $l); local st=$(cut -d'|' -f2 <<<"$s" | sed 's/^ //;s/ $//'); DEEP=16 ./parts.sh ctl-all.log 4 280 "$n-$1" "$st" --par 8 --aref 4 --one --flat "${@:2}" $(cut -d'|' -f3 <<<"$s"); }
g nN.txt NS-kgym-h10 k710 --under 5115.34 --smem 6700 --lets 1
g nF.txt FS-sxny tom --under 5000.39 --lets 2
g nF.txt FS-sxny v2b --under 5110.88 --smem 6700 --lets 1
