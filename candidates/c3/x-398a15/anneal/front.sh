#!/bin/bash
# front.sh SECS NAME..: goes on with each contract's archive (arch/NAME.tsv) from every program on disk, SECS of processor time each, all in one slot
A="$(cd "$(dirname "$0")" && pwd)"; cd $A; S=$1; shift
[ "$IN" ] || IN=1 exec ../slot.sh "$A/front.sh" $S "$@"
(cd crate && cargo build --release -q --target-dir target3 2>&1 | grep -E '^error' -A9)
../../../../.venv/bin/python pool.py "$@" > /dev/null
for n in "$@"; do ./crate/target3/release/anneal ../../../../lab/c3/work/$n.cases pool/$n.tok --state arch/$n.tsv --secs $S --wall $S --seed $RANDOM --stat ${O} $([ $n = two-of-three ] && echo --batch) > tmp/front-$n.out 2>&1; cat tmp/front-$n.out >> tmp/front-$n.all; done
