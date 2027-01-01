#!/bin/bash
# job9.sh: the 5,001 design on #equalsData (g1, 673 bits, 5,044.79; b87ff1's 668 at 5,002.52 if it's in starts/), no batch rule; 663 bits is about 4,958
A="$(cd "$(dirname "$0")" && pwd)"; cd $A; [ "$IN" ] || IN=1 exec ../slot.sh "$A/job9.sh"
export IN; NOBATCH=1 TAG=gapdata ./blind.sh 420 two-of-three 5000.38 starts/two-g1.src $(ls starts/two-668*.src 2>/dev/null); echo done
