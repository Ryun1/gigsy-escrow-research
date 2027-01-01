#!/bin/bash
cd "$(dirname "$0")"; S=../../x-398a15/slot.sh; export SL=1 JO=24 CO=112
$S ./run-q.sh q-le1-pick 43 1 120 pick
LT=1 $S ./run-q.sh q-lt1-pick 43 1 120 pick
$S ./run-q.sh q-le0-bnd 39 0 180 plain bnd
TIES=2 $S ./run-q.sh q-le0-47t 47 0 200
TIES=2 LT=1 $S ./run-q.sh q-lt0-47t 47 0 200
