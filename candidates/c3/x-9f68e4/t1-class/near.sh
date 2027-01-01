#!/bin/bash
# near.sh SECS: the two controls of 06:18: k710 must be found with the limit on; e716-gap with it off, and not with it on. Bodies open, then more
cd "$(dirname "$0")"; X=${X:-core/p10}; S=$1; shift; k="--inline --big --secs $S --par 8 --aref 4 --one --flat --ts 12 --hglue 4"
t(){ local n=$1 s=$2; shift 2; echo "-- $n: $($X "$s" $k "$@" | cut -c1-420)"; }
G='(\ k g y m [(\ h (case k [h h])) (\ h x n (case (T x y) ?59:n,m ?12:m))])'
t "k710, bodies open" "[(\ g [(\ u unit) (case (case SIGNERS [g g]) [g g])]) [$G KEYS]]" --glue 8 --kinds n:2,m:3,k:2,h:1 --self h --outer 3 --full k --mine g --lits 0 --under 5115.34 --smem 6700
t "k710, bodies open, under ours" "[(\ g [(\ u unit) (case (case SIGNERS [g g]) [g g])]) [$G KEYS]]" --glue 8 --kinds n:2,m:3,k:2,h:1 --self h --outer 3 --full k --mine g --lits 0 --under 5086.72 --smem 6700
E='[(\ ks [(\ t [(\ u unit) (case (case SIGNERS t) t)]) [(\ w (case ks [w w])) (\ s x n y (case (T x y) ?71:n ?12:))]]) KEYS]'
t "e716-gap, no limit" "$E" --glue 11 --kinds s:1,n:2 --self s --outer 3 --lits 0 --under 5090.11
t "e716-gap, limit on" "$E" --glue 11 --kinds s:1,n:2 --self s --outer 3 --lits 0 --under 5090.11 --smem 6700
