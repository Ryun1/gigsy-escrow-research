#!/bin/bash
# q2.sh: everything open under our best, signer limit on, one literal name at most (the start's function counts); resumable
cd "$(dirname "$0")"; export X=core/p13; A="--under 5086.72 --smem 6700 --lets 1"
./sweep2.sh nNS.txt s-NS.log 60 $A; ./sweep2.sh nFS.txt s-FS.log 60 $A; ./sweep2.sh nNK.txt s-NK.log 60 $A; ./sweep2.sh nFK.txt s-FK.log 60 $A
