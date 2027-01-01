#!/bin/bash
# q12.sh: signer limit on, G shapes first; waits for mains power. Resumable
cd "$(dirname "$0")"; export X=core/p15; A="--under 5000.005 --smem 6810"; B="--under 5086.72 --smem 6700"
./esc.sh g.txt G5000 $A --lets 2; ./esc.sh g.txt G5086 $B --lets 2; ./esc.sh gD.txt GD5086 $B --lets 2
./sweep3.sh noN.txt s5000.log 40 $A --lets 1; ./sweep3.sh prom2.txt s5000.log 10 --under 5000.005 --smem 6700 --lets 1
./esc.sh prom2.txt P5086 $B --lets 1; ./esc.sh promD2.txt PD5086 $B --lets 1; ./esc.sh prom2.txt PL5086 $B --lets 1 --lits 1; ./esc.sh prom2.txt PN5000 $A --lets 1 --nosort
