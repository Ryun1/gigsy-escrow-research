#!/bin/bash
# t1.sh: 9f68e4's commands 1, 5 and 2 of t1-class/memo.md, controls first; one job at a time through x-9f68e4/slot.sh
cd /Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/x-9f68e4/t1-class || exit 1; export X=core/p18; L=../../coord-f46f26/t1.log
say() { echo "$(date -u +%H:%M) $*" | tee -a $L; }
say "control 1 (must find 4,909.55)"; ../slot.sh ./run.sh q1D.txt QS-xnhy-lazy --par 8 --aref 4 --lets 3 --rich --nosort --known --under 4911.28 --secs 60 2>&1 | tail -4 | cut -c1-300 | tee -a $L
say "control g1 (must find 5,044.79 or less)"; grep '^GS-sxny-h10-miss ' gA.txt > gc.txt; ./sweep3.sh gc.txt O-ctl.log 240 --under 5044.80 --lets 2 2>&1 | tail -4 | cut -c1-300 | tee -a $L; tail -3 O-ctl.log | cut -c1-400 | tee -a $L
[ "$1" = ctl ] && exit
say "starter shapes on #equalsData"; ./esc.sh gA.txt OGD --under 5000.39 --lets 2 2>&1 | tail -6 | cut -c1-300 | tee -a $L
say end; grep -h FOUND OGD*.log | head | cut -c1-400 | tee -a $L
