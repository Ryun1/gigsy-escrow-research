#!/bin/bash
# q11.sh: signer limit on (3% over what fits is listed as found with its number, the rest as DEAR); G shapes first. Resumable
cd "$(dirname "$0")"; export X=core/p15; A="--under 5000.005 --smem 6810"; B="--under 5086.72 --smem 6810"
./esc.sh g.txt G5000 $A --lets 2; ./esc.sh g.txt G5086 $B --lets 2; ./esc.sh gD.txt GD5086 $B --lets 2
./sweep3.sh noN.txt s5000.log 40 $A --lets 1; ./sweep3.sh prom2.txt s5000.log 10 --under 5000.005 --smem 6700 --lets 1
./esc.sh prom2.txt P5086 $B --lets 1; ./esc.sh promD2.txt PD5086 $B --lets 1; ./esc.sh prom2.txt PL5086 $B --lets 1 --lits 1; ./esc.sh prom2.txt PN5000 $A --lets 1 --nosort
