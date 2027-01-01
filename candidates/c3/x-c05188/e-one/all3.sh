#!/bin/bash
cd "$(dirname "$0")"; S=../../x-398a15/slot.sh; export SL=1 JO=24 CO=112
while pgrep -f "e-one.*all2.sh|^.bin.bash ./all2.sh" >/dev/null; do sleep 3; done
TIES=2 $S ./run-t.sh le0-47t 47 0 240
TIES=2 LT=1 $S ./run-t.sh lt0-47t 47 0 240
