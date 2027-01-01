#!/bin/bash
# q5.sh: v2-b's bodies, main open, two literal names, or one and a literal as an argument
cd "$(dirname "$0")"; export X=core/p14; B='[(\ f ?) (\ s x n y (case (T x y) [(case n [s s] (\ q m t [(case m t) t])) y] (\ m t m)))]'; k="--inline --big --par 8 --aref 4 --one --ts 12 --hglue 4 --glue 11 --kinds s:1,n:2 --self s --outer 3 --first 9 --smem 6700"
DEEP=16 ./parts.sh q5.log 1 250 m1-lets2 "$B" $k --lets 2 --lits 0 --under 5086.705
DEEP=16 ./parts.sh q5.log 1 250 m1-lits1 "$B" $k --lets 1 --lits 1 --under 5086.705
DEEP=16 ./parts.sh q5.log 1 250 m1-ucase "$B" $k --lets 1 --lits 0 --ucase --under 5086.705
