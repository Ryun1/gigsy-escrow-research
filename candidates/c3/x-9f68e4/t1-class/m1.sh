#!/bin/bash
# m1.sh SECS UNDER ARGS..: v2-b's bodies, main open
cd "$(dirname "$0")"; S=$1; U=$2; shift 2; ${X:-core/p10} '[(\ f ?) (\ s x n y (case (T x y) [(case n [s s] (\ q m t [(case m t) t])) y] (\ m t m)))]' --inline --big --par 8 --aref 4 --one --ts 12 --hglue 4 --glue 11 --kinds s:1,n:2 --self s --outer 3 --first 9 --lits 0 --smem 6700 --under $U --secs $S --hist "$@" | cut -c1-600
