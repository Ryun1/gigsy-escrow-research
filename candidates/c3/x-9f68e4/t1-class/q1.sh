#!/bin/bash
# q1.sh: v2-b's bodies, main open: control (its own main found again, one literal name), then under ours, then with two; resumable
cd "$(dirname "$0")"; B='[(\ f ?) (\ s x n y (case (T x y) [(case n [s s] (\ q m t [(case m t) t])) y] (\ m t m)))]'; k="--inline --big --par 8 --aref 4 --one --ts 12 --hglue 4 --glue 11 --kinds s:1,n:2 --self s --first 9 --lits 0 --smem 6700"
DEEP=16 ./parts.sh q1.log 1 200 m1-lets1 "$B" $k --lets 1 --under 5086.72
DEEP=16 ./parts.sh q1.log 2 280 m1-control "$B" $k --lets 1 --under 5110.88
DEEP=16 ./parts.sh q1.log 2 280 m1-lets2 "$B" $k --lets 2 --under 5086.72
