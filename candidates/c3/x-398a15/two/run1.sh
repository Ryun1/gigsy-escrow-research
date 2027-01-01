#!/bin/bash
# run1.sh: my searches, one after the other; a finished one is skipped
cd "$(dirname "$0")"; r(){ [ -f log/$1.txt ] && grep -q choices log/$1.txt && return; ./s.sh "$@"; }
G='(\ x m z [(\ h [(case SIGNERS h) h]) (\ y n h (case (T x y) [(case n h (case m z)) h] m))])'; M='(\ g [(\ u unit) [(case [(case KEYS g) g] g) g]])'
K="--ts 13 --vs 8 --glue 5 --first 14 --under 5087"; KD="--ts 13 --vs 8 --glue 5 --first 14 --under 5087 --dummy --eqd 1"
# a unit as a value and as what a case is on
r uc-main ${T:-8} "[(\\ g ?) $G]" $K --ucase --eqd 0
r uc-miss ${T:-8} "[$M (\\ x m z [(\\ h [(case SIGNERS h) h]) (\\ y n h (case (T x y) ? m))])]" $K --ucase --eqd 0
r uc-hitmiss ${T:-8} "[$M (\\ x m z [(\\ h [(case SIGNERS h) h]) (\\ y n h (case (T x y) ? ?))])]" $K --ucase --eqd 0
r uc-inner ${T:-8} "[$M (\\ x m z [(\\ h ?) (\\ y n h (case (T x y) ? ?))])]" $K --ucase --eqd 0
r uc-d-main ${T:-8} "[(\\ g ?) ${G/T x/D x}]" --ts 13 --vs 8 --glue 5 --first 14 --under 5104 --ucase --eqd 1
r du-hitmiss ${T:-8} "[$M (\\ x m z [(\\ h [(case SIGNERS h) h]) (\\ y n h (case (D x y) ? ?))])]" --ts 13 --vs 8 --glue 5 --first 14 --under 5104 --dummy --eqd 1
r j-main ${T:-8} '[(\ j [(\ g ?) (\ x [[j SIGNERS] (\ y (case (D x y) j ?))])]) (\ l k [(case l k (\ k [k c])) k])]' ${KD/5087/5300}
r j-end ${T:-8} '[(\ j [(\ g ?) (\ x [[j SIGNERS] (\ y (case (D x y) j ?))])]) (\ l k [(case l k ?) k])]' $KD
r j-all ${T:-8} '[(\ j [(\ g ?) (\ x [[j SIGNERS] (\ y (case (D x y) ? ?))])]) (\ l k [(case l k ?) ?])]' $KD
r j-xm ${T:-8} '[(\ j [(\ g ?) (\ x m [[j SIGNERS] (\ y (case (D x y) ? ?))])]) (\ l k [(case l k ?) ?])]' $KD
r j-kl ${T:-8} '[(\ j [(\ g ?) (\ x [[j ?] SIGNERS])]) (\ k l [(case l k ?) ?])]' $KD
r j-bytes ${T:-8} '[(\ j [(\ g ?) (\ x [[j SIGNERS] (\ y (case (T x y) ? ?))])]) (\ l k [(case l k ?) k])]' $K --eqd 0
r j-bytes3 ${T:-8} '[(\ j [(\ g ?) (\ x [[[j SIGNERS] ?] ?])]) (\ l k e (case l ? ?))]' $K --eqd 0
r j-test ${T:-8} '[(\ j ?) (\ x l m (case l (\ y (case (T x y) ? ?)) ?))]' $K --eqd 0
r one-s ${T:-8} '[(\ f ?) (\ y n f x m (case (T x y) ? ?))]' $K --eqd 0 --ucase
r one-d ${T:-8} '[(\ f ?) (\ y n f x m (case (D x y) ? ?))]' $KD --ucase
r one-q ${T:-8} '[(\ f ?) (\ x m l (case l (\ y (case (D x y) ? ?)) ?))]' $KD --ucase
