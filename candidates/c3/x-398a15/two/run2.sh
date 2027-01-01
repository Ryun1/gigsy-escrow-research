#!/bin/bash
# run1.sh: my searches, one after the other; a finished one is skipped
cd "$(dirname "$0")"; r(){ [ -f log/$1.txt ] && grep -Eq "finished|, [0-9]{3,}\.[0-9]s" log/$1.txt && return; ./s.sh "$@"; }
G='(\ x m z [(\ h [(case SIGNERS h) h]) (\ y n h (case (T x y) [(case n h (case m z)) h] m))])'; M='(\ g [(\ u unit) [(case [(case KEYS g) g] g) g]])'
K="--ts 13 --vs 8 --glue 5 --first 14 --under 5087"; KD="--ts 13 --vs 8 --glue 5 --first 14 --under 5087 --dummy --eqd 1"
JB="--ts 13 --vs 8 --glue 7 --extra 3 --first 15 --under 5086.72"; O="--ts 13 --vs 8 --glue 12 --first 16 --under 5086.72"; I="--ts 13 --vs 8 --glue 7 --extra 7.5 --first 17 --under 5086.72"
T=${T:-120}
r uc-hitmiss2 $T "[$M (\\ x m z [(\\ h [(case SIGNERS h) h]) (\\ y n h (case (T x y) ? ?))])]" $I --ucase --eqd 0
r uc-inner2 $T "[$M (\\ x m z [(\\ h ?) (\\ y n h (case (T x y) ? ?))])]" $I --ucase --eqd 0
r uc-all $T "[(\\ g ?) (\\ x m z [(\\ h [(case SIGNERS h) h]) (\\ y n h (case (T x y) ? ?))])]" $I --ucase --eqd 0
r du-all $T "[(\\ g ?) (\\ x m z [(\\ h [(case SIGNERS h) h]) (\\ y n h (case (D x y) ? ?))])]" $I --dummy --ucase --eqd 1
r j-main2 $T '[(\ j [(\ g ?) (\ x [[j SIGNERS] (\ y (case (D x y) j ?))])]) (\ l k [(case l k (\ k [k c])) k])]' $JB --dummy --eqd 1
r j-end2 $T '[(\ j [(\ g ?) (\ x [[j SIGNERS] (\ y (case (D x y) j ?))])]) (\ l k [(case l k ?) k])]' $JB --dummy --eqd 1
r j-endb $T '[(\ j [(\ g ?) (\ x [[j SIGNERS] (\ y (case (T x y) j ?))])]) (\ l k [(case l k ?) k])]' $JB --eqd 0
r j-all2 $T '[(\ j [(\ g ?) (\ x [[j SIGNERS] (\ y (case (D x y) ? ?))])]) (\ l k [(case l k ?) ?])]' $JB --dummy --eqd 1
r j-xm2 $T '[(\ j [(\ g ?) (\ x m [[j SIGNERS] (\ y (case (D x y) ? ?))])]) (\ l k [(case l k ?) ?])]' $JB --dummy --eqd 1
r j-xm3 $T '[(\ j [(\ g ?) (\ x m [[j SIGNERS] (\ y (case (T x y) ? ?))])]) (\ l k [(case l k ?) ?])]' $JB --eqd 0
r j-kl2 $T '[(\ j [(\ g ?) (\ x [[j ?] SIGNERS])]) (\ k l [(case l k ?) ?])]' $JB --dummy --eqd 2
r j-three $T '[(\ j [(\ g ?) (\ x [[[j SIGNERS] ?] ?])]) (\ l k e (case l ? ?))]' $JB --eqd 0
r one-s2 $T '[(\ f ?) (\ y n f x m (case (T x y) ? ?))]' $O --eqd 0 --ucase
r one-d2 $T '[(\ f ?) (\ y n f x m (case (D x y) ? ?))]' $O --eqd 1 --ucase --dummy
r one-f2 $T '[(\ f ?) (\ f x m y n (case (D x y) ? ?))]' $O --eqd 1 --ucase --dummy
r one-q2 $T '[(\ f ?) (\ f x m l (case l (\ y (case (T x y) ? ?)) ?))]' $O --eqd 0 --ucase
r one-w2 $T '[(\ f ?) (\ x m f l (case l (\ y (case (D x y) ? ?)) ?))]' $O --eqd 1 --ucase --dummy
