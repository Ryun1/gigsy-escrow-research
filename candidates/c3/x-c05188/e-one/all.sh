#!/bin/bash
# waits its turn for each run, one after the other
cd "$(dirname "$0")"; S=../../x-398a15/slot.sh; export SL=1 JO=24 CO=112
$S ./run.sh le0-45b 45 0 150
LT=1 $S ./run.sh lt0-47 47 0 150
HOLES=4 $S ./run.sh le0-h 36 0 60
LT=1 HOLES=4 $S ./run.sh lt0-h 36 0 60
$S ./run.sh le1-pick 30 1 90 pick
LT=1 $S ./run.sh lt1-pick 30 1 90 pick
$S ./run.sh le0-bnd 30 0 90 plain bnd
LT=1 $S ./run.sh lt0-bnd 30 0 90 plain bnd
HOLES=4 $S ./run.sh le1-h 34 1 60
