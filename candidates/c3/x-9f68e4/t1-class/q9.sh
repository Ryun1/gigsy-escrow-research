#!/bin/bash
# q9.sh: the flat shapes that leave the inner rest unnamed (no --outer), and tom's program with everything open, no signer limit
cd "$(dirname "$0")"; export X=core/p14; A="--under 5000.005 --smem 6700 --lets 1"
s=$(grep "^FS-sxny " all.txt); st=$(cut -d'|' -f2 <<<"$s" | sed 's/^ //;s/ $//'); for l in 1 2; do DEEP=16 ./parts.sh ctl4.log 1 280 "FS-sxny-tom-lets$l" "$st" --par 8 --aref 4 --one --flat --under 5000.39 --lets $l $(cut -d'|' -f3 <<<"$s"); done
./sweep2.sh noN.txt s5000.log 40 $A; ./sweep2.sh noN.txt s5000L.log 40 $A --lits 1; ./sweep2.sh noN.txt s5000N.log 40 $A --nosort
