#!/bin/bash
# blind.sh SECS NAME LIVE START.src..: goes on from these starts alone (arch/NAME-TAG.tsv, TAG=blind unless given); LIVE is the price to beat
A="$(cd "$(dirname "$0")" && pwd)"; cd $A; S=$1; N=$2; L=$3; shift 3; T=$N-${TAG:-blind}
[ "$IN" ] || IN=1 exec ../slot.sh "$A/blind.sh" $S $N $L "$@"
(cd crate && cargo build --release -q --target-dir target3 2>&1 | grep -E '^error' -A9)
f=(); for x in "$@"; do f+=("$(cd "$(dirname "$x")" && pwd)/$(basename "$x")"); done; ./tok.sh tmp/$T.tok "${f[@]}"
./crate/target3/release/anneal ../../../../lab/c3/work/$N.cases tmp/$T.tok --state arch/$T.tsv --secs $S --wall $S --seed $RANDOM --best $L --stat $([ $N = two-of-three ] && [ ! "$NOBATCH" ] && echo --batch) > tmp/$T.out 2>&1; cat tmp/$T.out >> tmp/$T.all
