#!/bin/bash
# job3.sh: the repaired search on the other six best programs, 75 s each
cd "$(dirname "$0")"; R=$PWD/../../../..; C=$R/candidates/c3; S=$PWD
go() { cp $2 all-$1.src; (cd $R && .venv/bin/python lab/c3/cases.py tok $S/all-$1.src); clean/target/release/moves $R/lab/c3/work/$1.cases all-$1.tok --secs 75 --width 60 > all-$1.log 2>&1; }
go secret $C/secret/best-2234.src; go two-of-three $C/two-of-three/best-5087.src; go shop $C/shop/best-5935.src; go swap $C/swap/best-6230.src; go counter $C/counter/best-7775.src; go escrow $C/escrow/best-10289.src
