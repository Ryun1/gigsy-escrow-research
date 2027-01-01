#!/bin/bash
# real.sh: escrow repairs under the live price; one run at a time, each about a minute at most
cd "$(dirname "$0")"; B=10173.7
echo "controls for the starts without a piece"; ./e.sh tag 10173.9 cw --lo 4 --hi 36 --secs 8 --total 50
for c in 1448-T sign poster deadline pay extra tag; do ./e.sh $c $B w1 --lo 4 --hi 30 --secs 8 --total 50; ./e.sh $c $B w2 --lo 31 --hi 40 --secs 14 --total 56; done
for c in 1448-T sign poster deadline pay extra tag; do ./e.sh $c $B k1 --kept 1 --lo 4 --hi 20 --secs 6 --total 55; ./e.sh $c $B k2 --kept 1 --lo 21 --hi 25 --secs 10 --total 56; ./e.sh $c $B k3 --kept 1 --lo 26 --hi 29 --secs 14 --total 56; done
for c in 1448-T sign poster deadline pay extra tag; do ./e.sh $c $B t1 --kept 2 --lo 4 --hi 16 --secs 8 --total 55; ./e.sh $c $B t2 --kept 2 --lo 17 --hi 20 --secs 10 --total 56; ./e.sh $c $B t3 --kept 2 --lo 21 --hi 23 --secs 14 --total 56; done
echo DONE
