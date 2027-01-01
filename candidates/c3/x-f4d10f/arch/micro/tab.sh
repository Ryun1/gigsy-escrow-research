#!/bin/bash
# tab.sh: every table change paired with every change of any kind; then the wide spread again with named builtins
cd "$(dirname "$0")"; for spec in counter:1 swap:1 escrow:4 time-lock:1 two-of-three:1 shop:1 owner:1 secret:1; do n=${spec%:*}; k=${spec#*:}; for ((i=0;i<k;i++)); do ./run.sh $n tab --secs 55 --part $i/$k --show 8 >> log/$n.tab 2>&1; done; echo "$n $(grep -c HIT log/$n.tab) $(grep 'opened' log/$n.tab | tr '\n' ';')"; done
sed -i '' 's/> log\/$n.wide/> log\/$n.wide2/; s/log\/$n.wide\([ );|]\)/log\/$n.wide2\1/g; s/log\/$n.wide$/log\/$n.wide2/' smooth2.sh; ./smooth2.sh
