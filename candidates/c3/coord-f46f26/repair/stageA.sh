#!/bin/bash
# stageA.sh DRAFT KEPT HI SLACK ROOM BELOW [SECS]: programs right but for DRAFT's own mistake, one part changed, into two/fv-*.tsv (needs two/DRAFT.cases from relax2.py)
cd "$(dirname "$0")/two" || exit 1; f=fv-$1-$2-$(date +%H%M%S); touch $f.tsv
nice ../target-v8/release/refill $1.cases $1.start.tok --sharp $f.sharp --free $1.free --repair --below $6 --room $5 --kept $2 --lo 4 --hi $3 --slack $4 --secs 5 --total ${7:-55} --many 400 --dump $f.tsv > $f.out 2>&1
echo "$f: $(tail -1 $f.out) $(cut -f3 $f.tsv | sort -u | wc -l) frames, cheapest $(sort -n $f.tsv | head -1 | cut -f1,2 | tr '\t' ' ')"
