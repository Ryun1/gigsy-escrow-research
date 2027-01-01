#!/bin/bash
A="$(cd "$(dirname "$0")" && pwd)"; cd $A; [ "$IN" ] || IN=1 exec ../slot.sh "$A/job2.sh"
export IN; ./blind.sh 260 two-of-three 5086.73 starts/two-v2b.src starts/two-s2.src ../two2/cl-K-b.src ../two2/b87-e.src; ./front.sh 230 two-of-three; echo done
