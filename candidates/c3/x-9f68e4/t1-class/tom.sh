#!/bin/bash
# tom.sh SECS: does the search find tom's 5,000.38 with more and more open? (no limit on strangers)
cd "$(dirname "$0")"; X=${X:-core/p9}; S=$1; shift; k="--inline --big --under 5000.39 --secs $S --glue 11 --hglue 4 --ts 12 --kinds s:1,n:2 --par 8 --aref 4 --hist --one --flat"; F='(\ s x n y (case (T x y) ?71:n ?12:))'
t(){ local n=$1 s=$2; shift 2; echo "-- $n: $($X "$s" $k "$@" | cut -c1-430)"; }
t "bodies" "[(\ o [(\ t [(\ u unit) (case (case SIGNERS t) t)]) [o $F]]) (\ w (case KEYS [w w]))]" --lits 1
t "bodies, end of main" "[(\ o [(\ t ?) [o $F]]) (\ w (case KEYS [w w]))]" --lits 1
t "all but the opener" "[(\ f [(\ o ?) (\ w (case KEYS [w w]))]) $F]" --lits 0
t "all" "[(\ f ?) $F]" --lits 0 --first 9
