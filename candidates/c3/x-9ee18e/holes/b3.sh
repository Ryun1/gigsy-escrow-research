#!/bin/bash
cd "$(dirname "$0")"; C=../..
L() { ./live.sh $1 $2 $3-w3 --lo 4 --hi 56 --slack 8 --secs 6 --total 40; ./live.sh $1 $2 $3-k3 --kept 1 --lo 4 --hi 40 --slack 8 --secs 4 --total 60;  ./live.sh $1 $2 $3-kk3 --kept 2 --lo 4 --hi 36 --slack 5 --secs 3 --total 60; }
if [ "$1" = live ]; then
L escrow ../proofs/FIND-10174.src e; L counter $C/counter/best-7721.src c; L two-of-three $C/two-of-three/w-b87ff1/g668-5002.src t; L two-of-three $C/two-of-three/batch-gap/5001c.src t5; L two-of-three ../own/u1.src u1; L two-of-three ../own/u3.src u3
fi
if [ "$1" = rep ]; then
R() { ./rep.sh $1 $2 $3-w $4 --lo 4 --hi 48 --max 52 --slack $5 --secs 5 --total 50; ./rep.sh $1 $2 $3-k $4 --kept 1 --lo 4 --hi 36 --max 50 --slack $5 --secs 4 --total 80; ./rep.sh $1 $2 $3-kk $4 --kept 2 --lo 4 --hi 30 --max 50 --slack $5 --secs 3 --total 80; }
R two-of-three d/UNSAFE-t-one.src R-one 5000.37 41; R two-of-three d/UNSAFE-t-nostr.src R-nostr 5000.37 50; R two-of-three ../../x-398a15/two5/UNSAFE-endless-lazy.src R-lazy 5000.37 23; R two-of-three ../../x-398a15/two3/UNSAFE-asc-d.src R-asc 5000.37 17
R counter d/UNSAFE-c-second-b.src R-second 7720.38 40; R counter climb/c-alone.src R-alone 7720.38 104; R counter climb/c-value.src R-value 7720.38 27; R counter climb/c-next.src R-next 7720.38 57
R escrow climb/e-signed.src R-signed 10173.77 40; R escrow climb/e-notposter.src R-notposter 10173.77 33
fi
