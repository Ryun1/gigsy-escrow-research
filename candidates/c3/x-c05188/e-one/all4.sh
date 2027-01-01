#!/bin/bash
cd "$(dirname "$0")"; S=../../x-398a15/slot.sh; export SL=1 JO=24 CO=112
three(){ ./run-p.sh le1-pick2 39 1 60 pick; LT=1 ./run-p.sh lt1-pick2 41 1 60 pick; HOLES=4 LT=1 ./run-p.sh lt0-h 38 0 40; HOLES=4 ./run-p.sh le1-pick-h 36 1 40 pick; }
[ "$1" = three ] && { three; exit; }
$S ./all4.sh three
$S ./run-p.sh le0-bnd2 34 0 120 plain bnd
TIES=2 $S ./run-p.sh le0-47t 47 0 200
TIES=2 LT=1 $S ./run-p.sh lt0-47t 47 0 200
