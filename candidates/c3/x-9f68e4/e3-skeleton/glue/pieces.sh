#!/bin/sh
# pieces.sh: finish the list of pieces, then solve what fits. Through slot.sh; run again to go on
cd "$(dirname "$0")" || exit 1; ulimit -t 290; P=../../../../../.venv/bin/python
[ -f front.ok ] || { $P -u front.py 7875.4 110 > front.log 2>&1; grep -q "| finished" front.log && : > front.ok; }
head -2 front.log; $P -u solve.py 7875.4 150
