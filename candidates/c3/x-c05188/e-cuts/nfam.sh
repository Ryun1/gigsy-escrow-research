#!/bin/bash
# nfam.sh: 9ee18e's cheap wrong payments (time bound as the payment's end) through the repair tool, after rerun.py. Control: n3 with [#constrData kt ex] as the piece must give 10,173.781.
cd "$(dirname "$0")"; until grep -q "^DONE\|FAILED\|Error" rerun.log; do sleep 20; done
R=../../coord-f46f26/repair/run.sh; P="$(cd /Users/xxxx/auto-research/gigsy-escrow-research; .venv/bin/python - <<'P'
import subprocess
t=open('candidates/c3/coord-f46f26/repair/out/c051-e-extra-c2/good.tok').read().split() if __import__('os').path.exists('candidates/c3/coord-f46f26/repair/out/c051-e-extra-c2/good.tok') else []
i=next(k for k in range(len(t)) if t[k:k+4]==['a','a','b','constrData'] and t[k+6]=='v'); print(' '.join(t[i:i+8]))
P
)"; echo "piece: $P"
$R escrow candidates/c3/x-c05188/e-cuts/UNSAFE-n3.src c051-e-n3-ctl 10173.9 --piece "$P" --room 480 --slack 24 --lo 4 --hi 24 --secs 5 --total 30 | cut -c1-300
for n in n4 n3 n1; do for a in "w1 --lo 4 --hi 34 --secs 10 --total 56" "w2 --lo 35 --hi 44 --secs 25 --total 57" "k1 --kept 1 --lo 4 --hi 22 --secs 8 --total 56" "k2 --kept 1 --lo 23 --hi 27 --secs 20 --total 57" "k3 --kept 1 --lo 28 --hi 31 --secs 25 --total 57" "t1 --kept 2 --lo 4 --hi 18 --secs 10 --total 56" "t2 --kept 2 --lo 19 --hi 23 --secs 20 --total 57"; do ./e.sh $n 10173.7 $a; done; done; echo DONE
