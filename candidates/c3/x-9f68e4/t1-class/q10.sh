#!/bin/bash
# q10.sh: with the signer limit, resumable: the shapes whose loop sees the function that starts the inner list (G), then the rest, first under 5,000.00
cd "$(dirname "$0")"; export X=core/p14; A="--under 5000.005 --smem 6700"; B="--under 5086.705 --smem 6700"
./sweep2.sh g1.txt g5000.log 20 $A --lets 2
./sweep2.sh prom2.txt s5000.log 10 $A --lets 1
./sweep2.sh g2.txt g5000.log 20 $A --lets 2
./sweep2.sh g2D.txt g5000D.log 20 $A --lets 2
./sweep2.sh promD2.txt s5000D.log 10 $A --lets 1
./sweep2.sh prom2.txt s5000N.log 10 $A --lets 1 --nosort
./sweep2.sh prom2.txt s5000L.log 10 $A --lets 1 --lits 1
./sweep2.sh noN.txt s5000.log 40 $A --lets 1
./sweep2.sh prom2.txt s5086.log 25 $B --lets 1
