#!/bin/sh
# cases.sh VARIANT DIR: dump every test set for that variant's kind of transaction into DIR, 4 at a time
mkdir -p $2; D="python3 $(dirname "$0")/dump2.py $1"
printf '%s\n' "awards 0 0 awards" "refunds 0 0 refunds" "marker 0 0 marker" "grid 0 0 grid" "redeem 0 0 redeem" "samekey 0 0 samekey" "datumwinner 0 0 datumw" "creds+tokens 0 0 extra" "fuzz 60000 21 fuzz" "ledger 40000 22 ledger" "targeted 30000 23 targeted" "deco 40000 24 deco" "swap 25000 25 swap" |
grep "${3:-.}" | while read t n s o; do case $n in 0) n= s=;; esac; echo "$D $t $2/$o.txt $n $s"; done | xargs -P4 -I{} sh -c "{} | tail -1"
