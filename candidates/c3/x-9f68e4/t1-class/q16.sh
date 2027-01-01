#!/bin/bash
# q16.sh: what's worth running on battery: the 16 walk-behind-the-match shapes (Data, bytes); p's body, then main open on the endless-lazy start; g1 as control and the 8 shapes nearest tom's on Data. Resumable
cd "$(dirname "$0")"; export X=core/p18; A="--under 5000.39 --lets 3"; touch QE.log
g(){ local t=$1 f=$2 j=$3 s=$4; shift 4; grep -q "^## $t $f $j $* | " QE.log && return
 while :; do until ../ok.sh; do sleep 20; done; r=$(T=$t ../slot.sh ./$f.sh $j $s 5000.39 "$@" --wrongs 0 | cut -c1-900); grep -q choices <<<"$r" && break; sleep 20; done; echo "## $t $f $j $* | $r" >> QE.log; }
OPT= ./esc.sh q1D.txt Q1D $A --rich --nosort; OPT= ./esc.sh q1.txt Q1B $A --rich --nosort
g D qe P 280; g D qe C 280
grep '^GS-sxny-h10-miss ' gA.txt > gc.txt; head -8 gA.txt > gA8.txt
./sweep3.sh gc.txt O-ctl.log 240 --under 5044.80 --lets 2; ./esc.sh gA8.txt O8D --under 5000.39 --lets 2
