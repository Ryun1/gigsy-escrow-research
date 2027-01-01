#!/bin/bash
cd "$(dirname "$0")"; export MS=5 RS=10
for f in alone second next value inline address spend; do ./climb.sh counter $f ../../counter/best-7721.src c-$f 3; done
for f in distinct second first spend; do ./climb.sh two-of-three $f ../../two-of-three/w-b87ff1/g668-5002.src t-$f 3; done
for f in signed tag one wallet notposter own value plain winner nofield strict after start spend; do ./climb.sh escrow $f ../proofs/FIND-10174.src e-$f 2; done
