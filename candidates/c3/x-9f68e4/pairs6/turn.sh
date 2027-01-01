#!/bin/bash
# turn.sh SEED NAME TARGET PHASE: phase 0 is modes tab and mix; phase 1 to 4 is mode two, parts 3(PHASE-1) to 3(PHASE-1)+2 of 12, 80 s each. About 4 minutes at most. Logs log/SEED.MODE
cd "$(dirname "$0")/../../../.." || exit 1; D=candidates/c3/x-9f68e4/pairs6; S=$1; N=$2; T=$3; p=$4
go() { o=$1; m=$2; shift 2; $D/pairs candidates/c3/x-f4d10f/arch/micro/cases/$N.cases $D/seeds/$S.tok $T $m --show 6 "$@" > $D/log/$S.$o 2>&1; }
if [ "$p" = 0 ]; then go tab tab --secs 60; go mix mix --secs 120; else for i in 0 1 2; do k=$((3*(p-1)+i)); go two$k two --secs 80 --part $k/12; done; fi
