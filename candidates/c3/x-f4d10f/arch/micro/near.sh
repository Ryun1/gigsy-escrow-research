#!/bin/bash
# near.sh: pairs from the programs that miss by a bit or two
cd "$(dirname "$0")"; R=$PWD
go() { n=$1; b=$2; m=$3; k=$4; for ((i=0;i<k;i++)); do SRC=$R/near/$n-$b.tok ./run.sh $n $m --secs 55 --part $i/$k --show 5 >> log/near-$n-$b.$m 2>&1; done; echo "$n $b $m hits $(grep -c HIT log/near-$n-$b.$m) $(grep opened log/near-$n-$b.$m | awk '{a+=$1;b+=$3}END{print a" of "b}')"; }
for m in tab mix; do go swap 848 $m 2; go counter 976 $m 2; go time-lock 704 $m 1; go two-of-three 651 $m 1; go shop 793 $m 1; go shop 795 $m 1; go secret 324 $m 1; go owner 483 $m 1; go time-lock 710 $m 1; go escrow 1478 $m 3; go swap 855 $m 2; go two-of-three 681 $m 1; done
go time-lock 704 two 4; go swap 848 two 8; go counter 976 two 12; go shop 793 two 6; go two-of-three 651 two 5
echo done
