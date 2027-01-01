#!/bin/bash
# run.sh NAME MODE [OPTIONS]: pairs on one live program, through slot.sh
cd /Users/xxxx/auto-research/gigsy-escrow-research || exit 1; M=candidates/c3/x-f4d10f/arch/micro; n=$1; mode=$2; shift 2
declare T; case $n in swap) T=6229;; counter) T=7774;; secret) T=2233;; owner) T=3306;; escrow) T=10288;; time-lock) T=4995;; shop) T=5934;; two-of-three) T=5086;; esac
F=${SRC:-$M/$n.tok}
exec candidates/c3/x-f4d10f/slot.sh $M/pairs/target/release/pairs $M/cases/$n.cases $F $T $mode "$@"
