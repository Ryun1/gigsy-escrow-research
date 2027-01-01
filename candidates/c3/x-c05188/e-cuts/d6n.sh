#!/bin/bash
# d6n.sh: the cheap wrong neighbours of d6b through the repair tool: no datum from the time bound (n4 one hole, n3 two), and one redeemer missing (d-single). One run at a time.
# Control: d6b-n3 with [#constrData kt ex] as the piece must come back to d6b, 10,182.00.
cd "$(dirname "$0")"; R=../../coord-f46f26/repair/run.sh
P=$(cd /Users/xxxx/auto-research/gigsy-escrow-research; .venv/bin/python - <<'P'
import sys; sys.path[:0]=['lab/c3','lab']
import cases,uplc
t=cases.tok(uplc.parse(''.join(l for l in open('candidates/c3/x-c05188/e-pairs/d6b.src') if l[0] not in '#;'))).split()
i=[k for k in range(len(t)) if t[k:k+4]==['a','a','b','constrData'] and t[k+6]=='v'][0]; print(' '.join(t[i:i+8]))
P
); echo "piece: $P"
$R escrow candidates/c3/x-c05188/e-cuts/UNSAFE-d6b-n3.src c051-e-d6b-n3-ctl 10182.1 --piece "$P" --room 480 --slack 24 --lo 4 --hi 24 --secs 5 --total 30 | cut -c1-260
for a in "w1 --lo 4 --hi 34 --secs 10 --total 56" "k1 --kept 1 --lo 4 --hi 22 --secs 8 --total 56" "t1 --kept 2 --lo 4 --hi 18 --secs 10 --total 56" "w2 --lo 35 --hi 44 --secs 25 --total 57" "k2 --kept 1 --lo 23 --hi 27 --secs 20 --total 57" "k3 --kept 1 --lo 28 --hi 31 --secs 25 --total 57" "t2 --kept 2 --lo 19 --hi 22 --secs 20 --total 57"; do for n in d6b-n4 d6b-n3 d-single; do ./e.sh $n 10173.0 $a; done; done; echo DONE
