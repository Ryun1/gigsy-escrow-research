#!/bin/bash
# one.sh SECS UNDER ARGS..: v2-b with both bodies open, with the two new rules
cd "$(dirname "$0")"; S=$1; U=$2; shift 2
for a in "--one" "--one --flat"; do echo "$a: $(core/p9 '[(\ t [(\ u unit) [(case [(case SIGNERS t) t] t) t]]) [(\ s (case KEYS [s s])) (\ s x n y (case (T x y) ?71:n ?12:))]]' --inline --big --under $U --secs $S --smem 6700 --glue 11 --hglue 4 --lits 0 --ts 12 --kinds s:1,n:2 --par 8 --aref 4 --hist $a "$@" | cut -c1-500)"; done
