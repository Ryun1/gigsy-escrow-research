#!/bin/bash
# ctl.sh: controls of the new class, the known cores written out (nothing open), then with main open
cd "$(dirname "$0")"; X=${X:-core/target/release/core2}; t(){ local n=$1 s=$2; shift 2; echo "-- $n: $($X "$s" --inline --big "$@" | cut -c1-${CUT:-420} | tr '\n' ' ')"; }
F='(\ s x n y (case (T x y) [(case n [s s] (\ q m (case m [o s]))) y] (\ m m)))'
F2='(\ s x n y (case (T x y) [(case n [s s] (\ q m t [(case m t) t])) y] (\ m t m)))'
t "tom written out, 5000.38" "[(\ o [(\ t [(\ u unit) (case (case SIGNERS t) t)]) [o $F]]) (\ w (case KEYS [w w]))]" --under 5200 --lits 2 --nosort
t "v2-b 5110.87" "[(\ f [(\ t [(\ u unit) [(case [(case SIGNERS t) t] t) t]]) [(\ s (case KEYS [s s])) f]]) $F2]" --under 5200 --lits 2 --nosort
for p in "" "--par 8 --aref 4"; do
t "tom, main open $p" "[(\ o ?) (\ w (case KEYS [w w]))]" --under 5000.5 --lits 1 --secs 1
t "v2's function, main open $p" "[(\ f ?) $F2]" --under 5111 --lits 0 --secs 5 --ts 12 $p
done
