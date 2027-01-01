#!/bin/bash
# search.sh SECS NAME FILE [NAME FILE ..]: moves.sh on each, one after another; run it through slot.sh
cd /Users/xxxx/auto-research/gigsy-escrow-research; D=candidates/c3/x-f4d10f/inversion; T=$1; shift; mkdir -p $D/found
while [ $# -gt 1 ]; do lab/c3/moves.sh $1 $D/$2.src $T 40 --seed ${SEED:-1} > $D/found/$2.log 2>&1; echo "$1 $2: $(grep FOUND $D/found/$2.log | sort -k2n | head -1)"; shift 2; done
