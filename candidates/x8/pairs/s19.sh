#!/bin/zsh
while pgrep -f "^/bin/zsh pairs/s15.sh" >/dev/null; do sleep 3; done
cp cases/all.sharp cases/n.sharp
./refill15 cases/q7.txt f1.tok --sharp cases/n.sharp --lo 66 --hi 76 --only 2 --start 54 --step 6 --secs 420 --cap 200000 > N2.log 2>&1
./refill15 cases/q7.txt base-11038.tok --sharp cases/n.sharp --lo 88 --hi 112 --only 6 --start 52 --step 4 --secs 200 --cap 100000 > N3.log 2>&1
