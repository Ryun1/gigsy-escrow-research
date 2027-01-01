#!/bin/bash
# q15.sh: "only the keys behind the matched one", every order, on Data and bytes: hit, end and what waits open (q1), then p's body and main (qe.sh P, WP, C, CP; q2). Then the older queue. Waits for mains power. Resumable
cd "$(dirname "$0")"; export X=core/p18; A="--under 5000.39 --lets 3"; touch QE.log
g(){ local t=$1 f=$2 j=$3 s=$4; shift 4; grep -q "^## $t $f $j $* | " QE.log && return
 while :; do until pmset -g batt | grep -q "AC Power"; do sleep 20; done; r=$(T=$t ../slot.sh ./$f.sh $j $s 5000.39 "$@" --wrongs 0 | cut -c1-900); grep -q choices <<<"$r" && break; sleep 20; done; echo "## $t $f $j $* | $r" >> QE.log; }
export OPT=; ./esc.sh q1D.txt Q1D $A --rich --nosort; ./esc.sh q1.txt Q1B $A --rich --nosort
unset OPT; g D qe P 280; g D qe C 280; g D qe WP 280 --rich
g D qa A 240 --rich; g D qa B 280; g D qa A 280 --rich --nosort; g T qa A 240 --rich --nosort; g D qa B 280 --rich; g D qa C 280
for s in 60 240; do ./sweep3.sh q2D.txt Q2D-$s.log $s $A; ./sweep3.sh q2.txt Q2B-$s.log $s $A; done
exec ./q13.sh
