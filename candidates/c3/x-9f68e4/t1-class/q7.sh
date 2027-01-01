#!/bin/bash
# q7.sh: all shapes under 5,000.00 with the signer limit, 10 s each: plain; on Data (keys outside); with one literal as an argument; names of mixed kinds. Resumable
cd "$(dirname "$0")"; export X=core/p14; A="--under 5000.005 --smem 6700 --lets 1"
./sweep2.sh ord2.txt s5000.log 10 $A
./sweep2.sh ordD.txt s5000D.log 10 $A
./sweep2.sh ord2.txt s5000L.log 10 $A --lits 1
./sweep2.sh ord2.txt s5000N.log 10 $A --nosort
