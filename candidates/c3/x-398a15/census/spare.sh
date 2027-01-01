#!/bin/bash
# spare.sh: shop-h5-false has 5 usable bits; look for a way to spend them (moves, then wide refill with slack 5)
cd "$(dirname "$0")"; R=/Users/xxxx/auto-research/gigsy-escrow-research
$R/lab/c3/moves.sh shop $PWD/run/shop.f786.src 100 40 > run/shop.f786.moves 2>&1
for k in 0 1; do wide/target2/release/refill $R/lab/c3/work/shop.cases run/shop.f786.tok --sharp run/shop.f786.sharp --wide --kept $k --lo 8 --hi 44 --slack 5 --secs 8 --total $((k*160+60)) > run/shop.f786-slack5-k$k.log 2>&1; done
