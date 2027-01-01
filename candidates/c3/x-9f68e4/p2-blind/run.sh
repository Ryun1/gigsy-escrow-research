#!/bin/bash
# run.sh NAME FILE SECS WIDTH SEED: one search through the shared slot, log beside the file
cd /Users/xxxx/auto-research/gigsy-escrow-research; F=$2
candidates/c3/x-9f68e4/slot.sh lab/c3/moves.sh $1 $F $3 $4 --seed $5 > ${F%.src}.$5.log 2>&1
tail -1 ${F%.src}.$5.log; grep FOUND ${F%.src}.$5.log | tail -1
