#!/bin/bash
# two.sh SEED: all pairs of small changes on one counter seed, in 8 parts inside one slot (about 6 minutes)
cd "$(dirname "$0")/../../../.." || exit 1; P=candidates/c3/x-398a15/pairs
for i in 0 1 2 3 4 5 6 7; do $P/target/release/pairs candidates/c3/x-f4d10f/arch/micro/cases/counter.cases $P/seeds/$1.tok 7720 two --secs 60 --show 4 --part $i/8 >> $P/log/$1.two8 2>&1; done
