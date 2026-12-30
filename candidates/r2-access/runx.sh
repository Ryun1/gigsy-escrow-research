#!/bin/bash
cd /Users/xxxx/auto-research/gigsy-escrow-research
for s in best-13135 q2; do d=candidates/r2-access/bx-$s; mkdir -p $d; cp candidates/r2-access/beam/*.py $d/
WILD=0.12 python3 $d/beam.py 420 20 45 candidates/r2-access/exact/$s.src > $d/log 2>&1; done
