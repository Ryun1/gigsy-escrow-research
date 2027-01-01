#!/bin/bash
# after count.sh: share the affected programs again with their own names allowed to stay (up to 5 names, every subset), in pieces of 40
S=../../x-398a15/slot.sh; W=../../../../lab/c3/work/escrow.cases
while pgrep -f 'orch/count.sh' > /dev/null; do sleep 5; done
python3 orch/pick.py > orch/pick.log 2>&1 || { echo "pick failed"; cat orch/pick.log; exit 1; }
cat orch/pick.log; n=$(wc -l < orch/redo.tok); i=0
while [ $i -lt $n ] && [ $i -lt 240 ]; do
  $S perl -e 'alarm shift; exec @ARGV' 240 tool/bin/l5 $W orch/redo.tok --skip $i --take 40 --from 2 --k 3 --slack 40 --show 1 --dumpn 5 --top 200 --live 10080.3 --dump orch/redo-$i.tsv > orch/redo-$i.log 2>&1
  echo "piece $i: exit $?, done $(grep -c 'programs made' orch/redo-$i.log) of 40, with a right result $(grep 'programs made' orch/redo-$i.log | grep -vc ' 0 right')"; i=$((i+40))
done
echo "cheapest right:"; cat orch/redo-*.tsv | grep -oE '^[0-9.]+' | sort -n | uniq -c | head -5
