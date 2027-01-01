#!/bin/bash
# run.sh SHAPE UNDER SECS ARGS..: one split on 9f68e4's core2 (its core/p18; nothing is written there). END, STEP, START, ROUND: a hole (?4 or more) unless given in the environment.
# G: names s x n y (g668's order). H: names x n h y (e2u's). Y: names y x n h (the signer first). GR, HR: the whole next-key round open too. GN, HN: no outer step p.
cd "$(dirname "$0")"; S=$1; U=$2; T=$3; shift 3; END=${END:-?}; STEP=${STEP:-?}; START=${START:-?}
M='[(\ u unit) (case (case SIGNERS w) w)]'; HIT='(\ m m)'
case $S in G*) N='s x n y'; R="[(case n [s s] $END) y]";; H*) N='x n h y'; R="[(case n h $END) h y]"; R="[[(case n h $END) h] y]";; Y*) N='y x n h'; R="[(case n [h y] $END) h]";; esac
case $S in ?R*) R=${ROUND:-?};; esac
B="(\\ $N (case (D x y) $R $HIT))"; I="[(\\ b [(\\ w $M) $START]) $B]"
case $S in *N) P="$I";; *) P="[(\\ p $I) $STEP]";; esac
exec ../../../x-9f68e4/t1-class/core/p18 "$P" --inline --big --glue 5 --hglue 1 --first 4 --lam 0 --ts 8 --vk 3 --vs 3 --par 8 --aref 4 --kinds n:2 --lets 3 --lits 1 --nosort --ucase --under $U --secs $T --show 4 "$@"
