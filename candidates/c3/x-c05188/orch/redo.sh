#!/bin/bash
# redo.sh: every repair run again with f46f26's tool after its third fix (14:17 UTC). Controls first; a check whose control fails gets no real runs.
# One run at a time, each under a minute.
cd "$(dirname "$0")"; C=/Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3; D=x-c05188/orch/cut
ctl(){ for r in n2c n2b n2a n1 nw n2d; do echo "CONTROL $2 $3 $r"; o=$(./rr.sh $1 $2 $3 $r); echo "$o"; grep -q "FOUND $4" <<<"$o" && return 0; done; return 1; }
for c in amt addr red; do
  ok=1; ctl 5936 shop-live $c 5934.68 || { ok=0; echo "FAILED shop $c"; }
  sw=1; ctl 6230 swap-live $c 6229.1 || { sw=0; echo "FAILED swap $c"; }
  for r in nw n1 n2a n2b n2c n2d; do
    [ $sw = 1 ] && for n in swap-live swap-loop swap-info swap-value; do echo "REAL"; ./rr.sh 6229.1 $n $c $r; done
    [ $ok = 1 ] && for n in shop-live shop-value; do echo "REAL"; ./rr.sh 5934.6 $n $c $r; done
  done
done
cd $C
tl(){ coord-f46f26/repair/run.sh time-lock candidates/c3/$D/$1-notime.src c051-$1-$2 $3 --piece "$(cat $D/$1-notime.piece)" --room 480 --slack 24 ${@:4}; }
echo "CONTROL time"; o=$(tl tl-live nw 4996 --lo 4 --hi 40 --secs 10 --total 55); echo "$o"
if grep -q "FOUND 4995.6" <<<"$o"; then for n in tl-live tl-twice tl-named; do
 echo REAL; tl $n nwr 4995.1 --lo 4 --hi 40 --secs 10 --total 55; tl $n n1 4995.1 --kept 1 --lo 4 --hi 24 --secs 12 --total 55
 tl $n n2a 4995.1 --kept 2 --lo 4 --hi 20 --secs 15 --total 56; tl $n n2b 4995.1 --kept 2 --lo 21 --hi 25 --secs 16 --total 56
done; else echo "FAILED time"; fi
echo DONE
