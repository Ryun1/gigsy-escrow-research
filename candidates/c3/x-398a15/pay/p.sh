#!/bin/bash
# p.sh FILE.src..: price and wrong answers of each
R=/Users/xxxx/auto-research/gigsy-escrow-research; cd "$R"
for f in "$@"; do b=$(basename $f); k=swap; [[ $b == *shop* ]] && k=shop
 echo "$b | $(bash lab/c3/moves.sh $k candidates/c3/x-398a15/pay/$b --check 2>&1 | tail -2 | tr '\n' ' ')"; done
