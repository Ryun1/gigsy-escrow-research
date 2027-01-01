#!/bin/bash
# ab.sh SECS UNDER ARGS..: the programs near tom's with parts open
cd "$(dirname "$0")"; X=${X:-core/target/release/core2}; S=$1; U=$2; shift 2
t(){ local n=$1 s=$2; shift 2; echo "-- $n | $U $* : $($X "$s" --inline --big --under $U --secs $S --smem 6700 --show 4 --glue 11 --hglue 4 "$@" | cut -c1-600)"; }
M='[(\ u unit) [(case [(case SIGNERS t) t] t) t]]'; F2='(\ s x n y (case (T x y) [(case n [s s] (\ q m t [(case m t) t])) y] (\ m t m)))'
k="--ts 12 --kinds s:1,n:2"
t "A main fixed, bodies open" "[(\ t $M) [(\ s (case KEYS [s s])) (\ s x n y (case (T x y) ?71:n ?12))]]" --lits 0 $k "$@"
t "A2 the last two t's open" "[(\ t [(\ u unit) (case (case SIGNERS t) t)]) [(\ s (case KEYS [s s])) (\ s x n y (case (T x y) ?71:n ?12))]]" --lits 0 $k "$@"
t "C b87, main fixed" "[(\ ks [(\ t [(\ u unit) (case (case SIGNERS t) t)]) [(\ w (case ks [w w])) (\ s x n y (case (T x y) ?71:n ?12))]]) KEYS]" --lits 0 $k "$@"
t "B main open" "[(\ f ?) $F2]" --lits 0 --ts 12 "$@"
