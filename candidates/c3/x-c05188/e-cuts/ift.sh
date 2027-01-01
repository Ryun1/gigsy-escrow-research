#!/bin/bash
# ift.sh: 9ee18e's three wrong starts (x-9ee18e/oneredeemer) through the repair tool under 10,173.0, one run at a time.
# base: neither tag nor one redeemer, 1,407 bits, growth to 56. nt: guard and tail in one, no tag, 1,452, growth to 11. sb: 1,461, one wrong. dl: 1,468, growth by a negative number is needed, so up to 3.
cd /Users/xxxx/auto-research/gigsy-escrow-research; Q=candidates/c3/x-9ee18e/oneredeemer; R=candidates/c3/coord-f46f26/repair/run.sh
r(){ f=$1; t=$2; s=$3; shift 3; $R escrow $Q/UNSAFE-$f.src c051-e-$t 10173.0 --room 480 --slack $s "$@" | grep -v "^#" | sed "s/^c051-e-$t: .*to beat/$t to beat/" | cut -c1-300; }
r base-no-tag-no-single base-w1 56 --lo 4 --hi 26 --secs 12 --total 57; r base-no-tag-no-single base-w2 56 --lo 27 --hi 34 --secs 25 --total 57
r ift-no-tag nt-w1 11 --lo 4 --hi 44 --secs 10 --total 57; r ift-no-tag nt-k1 11 --kept 1 --lo 4 --hi 30 --secs 10 --total 57; r ift-no-tag nt-t1 11 --kept 2 --lo 4 --hi 22 --secs 10 --total 57
r ift-dl dl-w1 3 --lo 4 --hi 52 --secs 10 --total 57; r ift-dl dl-k1 3 --kept 1 --lo 4 --hi 36 --secs 10 --total 57; r ift-dl dl-t1 3 --kept 2 --lo 4 --hi 26 --secs 10 --total 57
r base-no-tag-no-single base-k1 56 --kept 1 --lo 4 --hi 16 --secs 12 --total 57; r base-no-tag-no-single base-t1 56 --kept 2 --lo 4 --hi 13 --secs 12 --total 57
r sb-slot sb-w1 3 --lo 4 --hi 52 --secs 10 --total 57; r sb-slot sb-k1 3 --kept 1 --lo 4 --hi 36 --secs 10 --total 57; r sb-slot sb-t1 3 --kept 2 --lo 4 --hi 26 --secs 10 --total 57; echo DONE
