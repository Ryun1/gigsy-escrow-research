#!/bin/sh
# all.sh PARTS N SEED: the parts one after another, one core
cd /Users/xxxx/auto-research/gigsy-escrow-research; D=candidates/c3/x-f4d10f/red/counter-A/run; i=0
while [ $i -lt $1 ]; do perl -e 'alarm 150; exec @ARGV' nice -n 10 .venv/bin/python $D/attackA.py $i $1 $2 $3 > $D/out.$i.txt 2>&1 || echo "part $i failed"; i=$((i+1)); done; echo finished; date
