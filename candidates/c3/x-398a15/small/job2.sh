#!/bin/bash
# job2.sh: the repaired search (no batch budget in the price) on time-lock's four layouts, 80 s each
cd "$(dirname "$0")"; R=$PWD/../../../..; X=$R/candidates/c3/x-f4d10f
cp $R/candidates/c3/time-lock/best-4996.src tl-best.src; cp $X/arch/micro/near/time-lock-704.src tl-704.src; cp $X/arch/synth/found/tl-loop-in-argument-4996.src tl-arg.src; cp $X/arch/stack/tl-fA.src tl-fA.src
for f in tl-best tl-704 tl-arg tl-fA; do (cd $R && .venv/bin/python lab/c3/cases.py tok $OLDPWD/$f.src); clean/target/release/moves $R/lab/c3/work/time-lock.cases $f.tok --secs 80 --width 60 > $f.log 2>&1; done
