#!/bin/bash
# sweep.sh NAME K LIVE [options]: the sharing search from every core in lib/NAME.tok, in the shared slot
R=/Users/xxxx/auto-research/gigsy-escrow-research; D=$R/candidates/c3/x-13b178/letopt; cd $R; n=$1; k=$2; l=$3; shift 3
exec candidates/c3/x-398a15/slot.sh perl -e 'alarm shift; exec @ARGV' 240 $D/tool/target/release/letopt lab/c3/work/$n.cases $D/lib/$n.tok --only-full --k $k --live $l --slack 30 --show 1 --dump $D/out/sweep-$n.tsv --dumpn 5 --top 300 "$@"
