#!/bin/bash
# Searches from the new layouts, each job through the shared slot. Log: seeds.log
cd /Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3 || exit 1
C=/Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3; X=$C/x-c05188; S="x-398a15/slot.sh"
for l in "swap $X/stack/swap-chain-in-loop.src" "swap $X/ledger/w-info-as-value.src" "time-lock $X/signers/t-context-twice.src" "time-lock $X/signers/t-fields-named.src" "swap $X/stack/swap-chain-as-value.src" "shop $X/stack/shop-chain-as-value.src"; do
  set -- $l
  echo "## $(date -u +%H:%M) $1 $(basename $2) size"; $S tools-b87ff1/size.sh 90 $1 $2 --slack 130 --keep 25
  echo "## $(date -u +%H:%M) $1 $(basename $2) parts"; $S tools-b87ff1/parts.sh $1 $2 whole --lo 12 --hi 56 --secs 6 --total 90
done
echo ALLDONE
