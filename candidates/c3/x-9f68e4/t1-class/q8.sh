#!/bin/bash
# q8.sh: with the signer limit, resumable. prom: the 408 shapes whose loop can name itself. First under 5,000.00 (10 s a shape), then under our best (25 s)
cd "$(dirname "$0")"; export X=core/p14; A="--under 5000.005 --smem 6700 --lets 1"; B="--under 5086.705 --smem 6700 --lets 1"
./sweep2.sh prom.txt s5000.log 10 $A
./sweep2.sh promD.txt s5000D.log 10 $A
./sweep2.sh prom.txt s5000L.log 10 $A --lits 1
./sweep2.sh prom.txt s5000N.log 10 $A --nosort
./sweep2.sh prom.txt s5086.log 25 $B
./sweep2.sh promD.txt s5086D.log 25 $B
./sweep2.sh ord2.txt s5000.log 10 $A
