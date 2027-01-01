#!/bin/bash
# climb.sh NAME FACT START.src TAG [ROUNDS=2]: the cheapest program found near START that is right but for FACT (relaxed cases): moves 12 s, then refill whole parts, one kept, two rounds. Result in climb/TAG.src
cd "$(dirname "$0")" || exit 1; H=$PWD; R=$(cd ../../../..; pwd); C=$H/cases/$1-$2.cases; [ "$2" = full ] && C=$R/lab/c3/work/$1.cases; D=$H/climb/$4.d; mkdir -p $D/found; grep -v '^#' "$3" > $D/x.src; cd $D
MV=$R/candidates/c3/coord-f46f26/relax/size/target/release/moves; RF=$R/candidates/c3/coord-f46f26/repair/target/release/refill; PY=$R/.venv/bin/python
best() { awk '/^ *FOUND/{p=$2; if(m==""||p<m){m=p; sub(/^ *FOUND [0-9.]+ [0-9]+ bits: /,""); s=$0}} END{if(s!="")print s}' "$@"; }
for r in $(seq ${5:-2}); do
  cp x.src before.src; $PY $R/lab/c3/cases.py tok x.src || exit 1
  $MV $C x.tok --secs ${MS:-12} --slack 60 > mv.$r 2>&1; s=$(best mv.$r); [ -n "$s" ] && echo "$s" > x.src
  for k in 0 1; do $PY $R/lab/c3/cases.py tok x.src; $RF $C x.tok --sharp $$.$r.$k.sharp --kept $k --lo 4 --hi 44 --slack 6 --secs 3 --total ${RS:-15} > rf.$r.$k 2>&1; s=$(best rf.$r.$k); [ -n "$s" ] && echo "$s" > x.src; done
  cmp -s x.src before.src && break
done
cp x.src ../$4.src; $PY $H/facts.py what $1 ../$4.src
