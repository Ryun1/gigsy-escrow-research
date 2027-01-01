#!/bin/bash
# qe.sh A|W|P|WP|C SECS UNDER ARGS..: 398a15's UNSAFE-endless-lazy (one start p that is also the end). A: hit and end open; W: what waits too; P: p's body too; C: main too, p's body given; CP: everything
cd "$(dirname "$0")"; J=$1; S=$2; U=$3; shift 3; T=${T:-D}; H='?12'; E='?12'; W=unit; P='[[(case KEYS h) h] y]'
case $J in written) H='(\ m w (case m q))'; E=p;; hit) E=p;; A) ;; W) W='?10';; P) P='?40';; WP) W='?10'; P='?40';; C|CP) [ $J = CP ] && P='?40';; *) exit 2;; esac
F="(\\ x n h y [(\\ q (case ($T x y) [q y] $H)) [(case n h $E) h]])"
case $J in C|CP) M="[(\\ f ?40) $F]";; *) M="[(\\ u unit) [(case SIGNERS [p $F]) $W]]";; esac
exec ${X:-core/p18} "[(\\ p $M) (\\ h y $P)]" --inline --big --par 8 --aref 4 --glue 5 --hglue 1 --kinds n:2 --first 4 --lam 0 --ts 8 --vk 3 --vs 3 --lets 3 --lits 1 --under $U --secs $S --show 4 "$@"
