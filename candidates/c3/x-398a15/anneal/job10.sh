#!/bin/bash
# job10.sh: second signer starts at the keys after the match (two3: gap-after-d 719 bits 5,183.11, right; the wrong UNSAFE-asc-d is 686 bits 4,964.65), no batch rule
A="$(cd "$(dirname "$0")" && pwd)"; cd $A; [ "$IN" ] || IN=1 exec ../slot.sh "$A/job10.sh"
export IN; NOBATCH=1 TAG=gapafter ./blind.sh 420 two-of-three 5000.38 starts/two-after.src starts/two-open.src starts/two-peek.src; echo done
