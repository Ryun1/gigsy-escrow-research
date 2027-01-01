#!/bin/bash
A="$(cd "$(dirname "$0")" && pwd)"; cd $A; [ "$IN" ] || IN=1 exec ../slot.sh "$A/job5.sh"
export IN; ./blind.sh 110 swap 6229.18 starts/swap-ga.src starts/swap-s4.src starts/swap-s3.src starts/swap-s5.src; ./blind.sh 130 shop 5934.71 starts/shop-halign.src; ./front.sh 85 shop swap time-lock; echo done
