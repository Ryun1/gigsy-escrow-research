#!/bin/zsh
# the [None] list alone on the award path (f1), whole region and with the slack bit; then NoDatum+None in base-11038
while pgrep -f "pairs/p1.sh" >/dev/null; do sleep 5; done
./refill14 cases/q7.txt f1.tok --sharp cases/all.sharp --lo 66 --hi 76 --secs 0.01 --total 20 > N0.log 2>&1
./refill14 cases/q7.txt base-11038.tok --sharp cases/all.sharp --lo 88 --hi 112 --secs 0.01 --total 20 > N1.log 2>&1
for k in const bound; do ./refill7 cases/q7.txt pairs/p1-$k.tok --sharp cases/all.sharp --kept 1 --lo 16 --hi 44 --secs 4 --total 150 > pairs/old-$k.log 2>&1; done
