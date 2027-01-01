#!/bin/bash
# grade.sh: collects every program again and prices it for each contract (lib/NAME.tsv: price bits run wrong steps mtime hint path tok, cheapest first)
cd /Users/xxxx/auto-research/gigsy-escrow-research || exit 1; B=candidates/c3/x-398a15/breed; T=/tmp/breed398; mkdir -p $T
.venv/bin/python $B/collect.py $T/lib.tsv || exit 1
awk -F'\t' '$2!="escrow"' $T/lib.tsv > $T/small.in; awk -F'\t' '$2=="escrow"||$2=="-"' $T/lib.tsv > $T/escrow.in
for n in secret owner time-lock two-of-three shop swap counter escrow; do i=small; [ $n = escrow ] && i=escrow; l=999999; [ $n = escrow ] && l=11600
 echo -n "$n: "; $B/crate/target/release/breed grade lab/c3/work/$n.cases $T/$i.in $T/$n.un --limit $l --cap 400; sort -n $T/$n.un > $B/lib/$n.tsv; done
