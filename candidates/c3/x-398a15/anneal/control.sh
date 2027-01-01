#!/bin/bash
# control.sh TAG SECS NAME:SEED[:first]..: builds, then one run from each old program, all in one slot. "first": without the moves by value
A="$(cd "$(dirname "$0")" && pwd)"; cd $A; T=$1; S=$2; shift 2
[ "$IN" ] || IN=1 exec ../slot.sh "$A/control.sh" $T $S "$@"
(cd crate && cargo build --release -q --target-dir target3 2>&1 | grep -E '^error' -A9)
for x in "$@"; do IFS=: read n s o <<< "$x"; ./crate/target3/release/anneal ../../../../lab/c3/work/$n.cases tmp/$n-$s.tok --state tmp/$T-$n-$s$o.st --secs $S --wall $S --stat ${o:+--$o} > tmp/$T-$n-$s$o.out 2>&1; done
