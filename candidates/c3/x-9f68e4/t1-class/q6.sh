#!/bin/bash
# q6.sh: after q4: keys outside on Data; then all shapes with one literal as an argument, with a unit as a value, and with names of mixed kinds. Resumable
cd "$(dirname "$0")"; export X=core/p14; A="--under 5086.705 --smem 6700 --lets 1"
grep -E '^(DK|CK|EK|NK|FK)' all.txt | sed 's/(T x y)/(D x y)/' > allD.txt
./sweep2.sh allD.txt s-data.log 60 $A
./sweep2.sh all.txt s-lits1.log 60 $A --lits 1
./sweep2.sh all.txt s-ucase.log 60 $A --ucase
./sweep2.sh all.txt s-nosort.log 60 $A --nosort
