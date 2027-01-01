#!/bin/bash
# u.sh SHAPE UNDER SECS ARGS..: u1 and u3 on core2 with our own price table (core/open.txt: option named by a one-lambda case, its empty tail J on the stack).
# SHAPE = main + names. main: 1 = w then unit, (case (case S w) w) (u1); 3 = w takes a list, [w [w S]] (u3). names: H = x n h y, G = s x n y, Y = y x n h; R after them: the whole next-key round open; T: hit open too.
# END, STEP, START, ROUND, HITB: a hole unless given. In what comes out: (\ z error) under the start is the tail; everything in p, b and the start stands under (case OPTION (\ o ..)).
cd "$(dirname "$0")"; S=$1; U=$2; T=$3; shift 3; END=${END:-?}; STEP=${STEP:-?}; START=${START:-?}; HITB=${HITB:-(\\ m m)}
W="[(\\ a $START) (\\ z error)]"; case $S in 1*) M="(case (case SIGNERS w) w)";; 3*) M="[w [w SIGNERS]]";; esac; M=${MAIN:-$M}
case $S in ?G*) N='s x n y'; R="[(case n [s s] $END) y]";; ?H*) N='x n h y'; R="[[(case n h $END) h] y]";; ?Y*) N='y x n h'; R="[(case n [h y] $END) h]";; esac
case $S in ??R*) R=${ROUND:-?};; esac; case $S in *T) HITB='?';; esac
B="(\\ $N (case (D x y) $R $HITB))"
exec core/p18 "[(\\ p [(\\ b [(\\ w [(\\ u unit) $M]) $W]) $B]) $STEP]" --inline --big --glue 5 --hglue 1 --first 4 --lam 0 --ts 8 --vk 3 --vs 3 --par 8 --aref 4 --kinds n:2 --lets 3 --lits 1 --nosort --ucase --under $U --secs $T --show 4 "$@"
