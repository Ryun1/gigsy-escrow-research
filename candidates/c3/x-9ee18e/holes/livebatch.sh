#!/bin/bash
cd "$(dirname "$0")"; C=../..
run() { ./live.sh $1 $2 $3-k1 --kept 1 --lo 4 --hi 36 --slack 8 --secs 3 --total $4; ./live.sh $1 $2 $3-k2 --kept 2 --lo 4 --hi 32 --slack 4 --secs 2 --total $4; }
run escrow ../proofs/FIND-10174.src e 170; run counter $C/counter/best-7721.src c 120; run two-of-three $C/two-of-three/w-b87ff1/g668-5002.src t 120; run two-of-three $C/two-of-three/batch-gap/5001c.src t5 60
for x in "shop shop/best-5935" "swap swap/best-6230" "time-lock time-lock/best-4996" "owner owner/best-3350" "secret secret/best-2234"; do set -- $x; ./live.sh $1 $C/$2.src $1-w --lo 4 --hi 48 --slack 8 --secs 3 --total 40; run $1 $C/$2.src $1 50; done
