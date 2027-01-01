#!/bin/bash
cd "$(dirname "$0")"; S=../../x-398a15/slot.sh; export SL=1 JO=24 CO=112
while kill -0 1705 2>/dev/null; do sleep 2; done
$S ./run.sh le1-pick 38 1 200 pick
HOLES=4 $S ./run.sh le0-h 38 0 60
LT=1 HOLES=4 $S ./run.sh lt0-h 38 0 60
$S ./run.sh le0-bnd 34 0 120 plain bnd
LT=1 $S ./run.sh lt1-pick 36 1 150 pick
HOLES=4 $S ./run.sh le1-h 36 1 60
